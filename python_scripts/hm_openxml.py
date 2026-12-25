"""Low-level Open XML helpers that python-pptx does not expose directly:

* internal hyperlinks (jump to another slide)
* external hyperlinks (sibling deck / URL)
* hidden slides
* click-driven, line-by-line entrance animations (<p:timing>)
"""

from lxml import etree

from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.opc.constants import RELATIONSHIP_TYPE as RT

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def _rpr_of_run(run):
    return run._r.get_or_add_rPr()


def link_run_to_slide(run, target_slide):
    """Make a click on ``run`` jump to ``target_slide`` inside this deck."""
    rid = run.part.relate_to(target_slide.part, RT.SLIDE)
    rpr = _rpr_of_run(run)
    _set_hlink(rpr, rid, action="ppaction://hlinksldjump")


def link_run_external(run, address):
    """Make a click on ``run`` open ``address`` (URL or sibling file)."""
    rid = run.part.relate_to(address, RT.HYPERLINK, is_external=True)
    rpr = _rpr_of_run(run)
    _set_hlink(rpr, rid, action=None)


def _set_hlink(rpr, rid, action):
    for old in rpr.findall(qn("a:hlinkClick")):
        rpr.remove(old)
    xml = f'<a:hlinkClick {nsdecls("a", "r")} r:id="{rid}"'
    if action:
        xml += f' action="{action}"'
    xml += "/>"
    rpr.append(parse_xml(xml))


def mark_hidden(slide):
    """Hide a slide: skipped by Next/arrow in show, reachable by hyperlink."""
    slide._element.set("show", "0")


def _sp_target(spid, p_lo=None, p_hi=None):
    if p_lo is None:
        return f'<p:spTgt spid="{spid}"/>'
    return (
        f'<p:spTgt spid="{spid}"><p:txEl><p:pRg st="{p_lo}" end="{p_hi}"/>'
        f"</p:txEl></p:spTgt>"
    )


def build_timing(steps, fade_ms=450):
    """Return a <p:timing> element with one click step per item in ``steps``.

    ``steps`` is a list of either an integer shape id (animate the whole
    shape) or a tuple ``(spid, para_index)`` (animate a single paragraph).
    Each step reveals on its own mouse click, in order, using a fade-in.
    """
    cid = [1]

    def nid():
        cid[0] += 1
        return cid[0]

    step_parts = []
    for st in steps:
        if isinstance(st, tuple):
            target = _sp_target(st[0], st[1], st[1])
        else:
            target = _sp_target(st)
        outer, mid, eff = nid(), nid(), nid()
        set_t, anim_t = nid(), nid()
        step_parts.append(
            f"""
      <p:par>
        <p:cTn id="{outer}" fill="hold">
          <p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>
          <p:childTnLst>
            <p:par>
              <p:cTn id="{mid}" fill="hold">
                <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                <p:childTnLst>
                  <p:par>
                    <p:cTn id="{eff}" presetID="10" presetClass="entr" presetSubtype="0"
                           fill="hold" grpId="0" nodeType="clickEffect">
                      <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                      <p:childTnLst>
                        <p:set>
                          <p:cBhvr>
                            <p:cTn id="{set_t}" dur="1" fill="hold">
                              <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                            </p:cTn>
                            <p:tgtEl>{target}</p:tgtEl>
                            <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                          </p:cBhvr>
                          <p:to><p:strVal val="visible"/></p:to>
                        </p:set>
                        <p:animEffect transition="in" filter="fade">
                          <p:cBhvr>
                            <p:cTn id="{anim_t}" dur="{fade_ms}"/>
                            <p:tgtEl>{target}</p:tgtEl>
                          </p:cBhvr>
                        </p:animEffect>
                      </p:childTnLst>
                    </p:cTn>
                  </p:par>
                </p:childTnLst>
              </p:cTn>
            </p:par>
          </p:childTnLst>
        </p:cTn>
      </p:par>"""
        )

    body = "".join(step_parts)
    xml = f"""<p:timing {nsdecls("p", "a", "r")}>
  <p:tnLst>
    <p:par>
      <p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">
        <p:childTnLst>
          <p:seq concurrent="1" nextAc="seek">
            <p:cTn id="2" dur="indefinite" nodeType="mainSeq">
              <p:childTnLst>{body}
              </p:childTnLst>
            </p:cTn>
            <p:prevCondLst>
              <p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
            </p:prevCondLst>
            <p:nextCondLst>
              <p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
            </p:nextCondLst>
          </p:seq>
        </p:childTnLst>
      </p:cTn>
    </p:par>
  </p:tnLst>
</p:timing>"""
    return parse_xml(xml)


def animate_click_sequence(slide, shapes):
    """Attach a click-triggered fade-in sequence to ``shapes`` (in order)."""
    if not shapes:
        return
    sld = slide._element
    for old in sld.findall(qn("p:timing")):
        sld.remove(old)
    timing = build_timing([s.shape_id for s in shapes])
    # timing must follow cSld / clrMapOvr and precede extLst
    ext = sld.find(qn("p:extLst"))
    if ext is not None:
        ext.addprevious(timing)
    else:
        sld.append(timing)


def animate_paragraph_sequence(slide, textbox, count):
    """Reveal ``count`` paragraphs of one text box, one click at a time."""
    if not count:
        return
    sld = slide._element
    for old in sld.findall(qn("p:timing")):
        sld.remove(old)
    steps = [(textbox.shape_id, i) for i in range(count)]
    timing = build_timing(steps)
    ext = sld.find(qn("p:extLst"))
    if ext is not None:
        ext.addprevious(timing)
    else:
        sld.append(timing)


def selfcheck():
    el = build_timing([1, (2, 0)])
    s = etree.tostring(el)
    assert b"animEffect" in s and b"pRg" in s
    return len(s)


if __name__ == "__main__":
    print("timing bytes:", selfcheck())
