# -*- coding: utf-8 -*-
"""클리닉 설명서 HTML 생성기. 실행: python3 build.py  ->  guide.html"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = r"""
@font-face{font-family:P;src:url(fonts/Pretendard-Regular.otf);font-weight:400}
@font-face{font-family:P;src:url(fonts/Pretendard-Medium.otf);font-weight:500}
@font-face{font-family:P;src:url(fonts/Pretendard-SemiBold.otf);font-weight:600}
@font-face{font-family:P;src:url(fonts/Pretendard-Bold.otf);font-weight:700}
@font-face{font-family:P;src:url(fonts/Pretendard-ExtraBold.otf);font-weight:800}
:root{
  --navy:#14233f;--ink:#1f2937;--sub:#5b6577;--mute:#8a93a3;--line:#e3e7ee;--soft:#f4f6fa;
  --ac:#2f6df6;--ac-soft:#e8f0ff;--o:#159a5b;--o-soft:#e5f6ee;--t:#d98a00;--t-soft:#fff4dc;
  --x:#d64545;--x-soft:#fde9e9;--s:#7a4fd6;--s-soft:#efe8fd;--tl:#0f8f8a;--tl-soft:#e1f5f4;
  --in:#4f46e5;--in-soft:#ecebfd;
}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:P,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact;word-break:keep-all;line-break:strict}
.page{width:210mm;height:297mm;padding:13mm 17mm 0;position:relative;overflow:hidden;page-break-after:always}
.page:last-child{page-break-after:auto}
.c1{--c:var(--ac);--cs:var(--ac-soft)} .c2{--c:var(--in);--cs:var(--in-soft)}
.c3{--c:var(--o);--cs:var(--o-soft)} .c4{--c:var(--t);--cs:var(--t-soft)}
.c5{--c:var(--s);--cs:var(--s-soft)} .c6{--c:var(--tl);--cs:var(--tl-soft)}
.c7{--c:var(--x);--cs:var(--x-soft)}

.meta{display:flex;justify-content:space-between;align-items:center;font-size:8.8pt;color:var(--sub);font-weight:600;padding-bottom:3.2mm;border-bottom:1px solid var(--line)}
.meta b{color:var(--navy);font-weight:700}
.meta i{font-style:normal;color:#c3c9d4;margin:0 2mm}
.meta .tag{border:1px solid var(--navy);color:var(--navy);border-radius:20px;padding:.9mm 3.4mm;font-weight:700;font-size:8.3pt}
.foot{position:absolute;left:17mm;right:17mm;bottom:8mm;display:flex;justify-content:space-between;font-size:8.3pt;color:#9aa3b2;border-top:1px solid var(--line);padding-top:2.8mm}

/* overview */
.hero{padding:8mm 0 7mm}
.kick{font-size:10.5pt;font-weight:700;color:var(--ac);margin-bottom:2.5mm}
h1{font-size:23pt;line-height:1.3;font-weight:800;color:var(--navy);letter-spacing:-.025em}
h1 u{text-decoration:none;box-shadow:inset 0 -3mm 0 var(--ac-soft)}
.hero p{margin-top:3.5mm;font-size:11pt;color:var(--sub);line-height:1.6}
.hero p b{color:var(--ink)}
.sh{display:flex;align-items:center;gap:2.5mm;margin:0 0 4.5mm}
.sh .n{flex:none;width:6mm;height:6mm;border-radius:50%;background:var(--navy);color:#fff;font-size:9pt;font-weight:700;display:flex;align-items:center;justify-content:center}
.sh h2{font-size:13pt;font-weight:800;color:var(--navy)}
.sh .r{margin-left:auto;font-size:9.2pt;color:var(--sub);font-weight:600}
.sec{margin-bottom:8mm}
.why3{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.wc{border-radius:4mm;padding:4.5mm;background:var(--soft)}
.wc .q{font-size:20pt;font-weight:800;color:#c9d2e3;line-height:1;margin-bottom:1.5mm}
.wc .h{font-size:10.6pt;font-weight:700;color:var(--navy);line-height:1.45}
.so{margin-top:3mm;background:var(--navy);color:#fff;border-radius:4mm;padding:4mm 5.5mm;display:flex;align-items:center;gap:4mm}
.so .l{font-size:9.5pt;font-weight:700;color:#9dbbff;white-space:nowrap}
.so .t{font-size:10.6pt;font-weight:600;line-height:1.5}
.flow{display:grid}
.step{text-align:center;padding:0 .8mm;position:relative}
.step .c{width:12mm;height:12mm;border-radius:50%;background:var(--cs);color:var(--c);font-weight:800;font-size:12.5pt;display:flex;align-items:center;justify-content:center;margin:0 auto 2.5mm;position:relative;z-index:1}
.step:not(:last-child)::after{content:"";position:absolute;top:6mm;left:calc(50% + 6.5mm);right:calc(-50% + 6.5mm);border-top:2px dashed #c3cde0}
.step .h{font-size:10.8pt;font-weight:700;color:var(--navy);margin-bottom:1mm}
.step .d{font-size:8.9pt;color:var(--sub);line-height:1.4}
.step .pg{margin-top:1.8mm;font-size:8pt;color:var(--mute);font-weight:600}
.groups{display:grid;gap:3mm;margin-top:4mm}
.groups div{border-radius:2mm;padding:1.8mm;text-align:center;font-size:9pt;font-weight:700}
.grades{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}
.g{border:1.2px solid var(--line);border-radius:4mm;padding:4.5mm 5mm;border-top:4px solid var(--c)}
.g .hd{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2mm}
.g .nm{font-size:13pt;font-weight:800;color:var(--navy)}
.g .tm{font-size:9.3pt;font-weight:700;color:var(--sub)}
.g .when{display:inline-block;font-size:8.6pt;font-weight:700;color:#fff;background:var(--c);border-radius:1.5mm;padding:.7mm 2.2mm;margin-bottom:2.2mm}
.g .what{font-size:10.2pt;font-weight:700;margin-bottom:1.2mm}
.g .why{font-size:9.2pt;color:var(--sub);line-height:1.5}
.g .fol{margin-top:2.5mm;padding-top:2.5mm;border-top:1px dashed var(--line);font-size:9.2pt}
.g .fol b{color:var(--c)}
.note{display:flex;justify-content:space-between;margin-top:2.8mm;font-size:9pt;color:var(--sub)}
.note b{color:var(--navy)}
.shift{display:grid;grid-template-columns:1fr 8mm 1fr;align-items:stretch}
.shift .bx{border-radius:4mm;padding:4.5mm 5mm}
.shift .bx.n{background:var(--soft)}
.shift .bx.e{background:var(--navy);color:#fff}
.shift .l{font-size:8.8pt;font-weight:700;color:var(--mute);margin-bottom:1.2mm}
.shift .e .l{color:#9dbbff}
.shift .t{font-size:11pt;font-weight:700;line-height:1.45}
.shift .ar{display:flex;align-items:center;justify-content:center;color:#b5bfcf;font-size:15pt;font-weight:700}
.callout{display:flex;gap:6mm;align-items:center;border:1.5px solid var(--navy);border-radius:4mm;padding:5mm 6.5mm}
.callout .h{font-size:13pt;font-weight:800;color:var(--navy);white-space:nowrap;line-height:1.35}
.callout .d{font-size:10.2pt;color:var(--sub);line-height:1.6}
.callout .d b{color:var(--ink)}

/* step pages */
.track{display:flex;gap:1.5mm;margin:5mm 0 0}
.track span{flex:1;text-align:center;font-size:8.3pt;font-weight:700;color:var(--mute);border-radius:1.6mm;padding:1.7mm 0;background:var(--soft);white-space:nowrap}
.track span.done{color:var(--c);background:var(--cs)}
.track span.on{color:#fff;background:var(--c)}
.shead{display:grid;grid-template-columns:24mm 1fr;gap:6mm;align-items:center;padding:10mm 0 7mm}
.shead .big{width:24mm;height:24mm;border-radius:50%;background:var(--cs);color:var(--c);font-size:30pt;font-weight:800;display:flex;align-items:center;justify-content:center}
.shead .k{font-size:10pt;font-weight:700;color:var(--c);margin-bottom:1mm}
.shead h1{font-size:27pt;margin-bottom:2mm}
.shead .lead{font-size:14pt;font-weight:600;color:var(--ink);line-height:1.45}
.shead .lead b{color:var(--c);font-weight:800}
.lab{font-size:10pt;font-weight:800;color:var(--navy);margin:0 0 3mm;display:flex;align-items:center;gap:2mm}
.lab::before{content:"";width:1.2mm;height:4mm;border-radius:1mm;background:var(--c)}
.dolist{display:flex;flex-direction:column;gap:2.4mm;margin-bottom:6.5mm}
.dolist div{display:grid;grid-template-columns:8mm 1fr;align-items:center;gap:3mm;border:1.2px solid var(--line);border-radius:3mm;padding:3.4mm 4mm;font-size:11.2pt;line-height:1.5}
.dolist i{font-style:normal;width:7mm;height:7mm;border-radius:50%;background:var(--cs);color:var(--c);font-weight:800;font-size:10pt;display:flex;align-items:center;justify-content:center}
.wk{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:7mm}
.wk>div{border-radius:4mm;padding:4.5mm 5mm}
.wk .w{background:var(--soft)}
.wk .k2{background:var(--cs)}
.wk .qq{display:flex;align-items:center;gap:2.2mm;font-size:10.2pt;font-weight:800;color:var(--navy);padding-bottom:2.5mm;margin-bottom:2.5mm;border-bottom:1px dashed rgba(20,35,63,.15)}
.wk .aa{display:grid;grid-template-columns:6.5mm 1fr;gap:2.2mm;align-items:start}
.bq,.ba{width:6.5mm;height:6.5mm;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:9.5pt;font-weight:800;flex:none}
.bq{background:var(--navy);color:#fff}
.ba{background:#fff;color:var(--c);border:1.5px solid var(--c)}
.wk .k2 .bq{background:var(--c)}
.wk p{font-size:10.4pt;font-weight:500;line-height:1.55;color:var(--ink)}
.wk p b{font-weight:800;color:var(--navy)}
.sh .n.qb{background:var(--ac)}
.so .l .ab{display:inline-flex;width:6mm;height:6mm;border-radius:50%;background:#fff;color:var(--navy);font-size:9pt;font-weight:800;align-items:center;justify-content:center;margin-right:2mm}

/* extras */
.nums{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.nums>div{border:1.2px solid var(--line);border-radius:3.5mm;padding:4mm 3mm;text-align:center}
.nums .v{font-size:17pt;font-weight:800;color:var(--navy);line-height:1.1}
.nums .v.hl{color:var(--c)}
.nums .t{font-size:8.9pt;color:var(--sub);margin-top:1.5mm;line-height:1.4}
.book{display:grid;grid-template-columns:1fr 12mm 1fr;align-items:stretch}
.book .bx{border-radius:4mm;padding:5mm;display:flex;gap:4mm;align-items:center}
.book .bx svg{width:12mm;height:12mm;flex:none}
.book .h{font-size:12pt;font-weight:800;color:var(--navy)}
.book .d{font-size:9.6pt;color:var(--sub);margin-top:1mm;line-height:1.45}
.book .ar{display:flex;align-items:center;justify-content:center;color:#b5bfcf;font-size:16pt;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}
.mini{border-radius:3.5mm;padding:4mm 4.5mm;background:var(--soft)}
.mini .h{font-size:11pt;font-weight:800;color:var(--navy);margin-bottom:1.2mm}
.mini .d{font-size:9.8pt;color:var(--sub);line-height:1.5}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.cd{border-radius:4mm;padding:5mm 3mm 4.5mm;background:var(--cs);text-align:center}
.cd .sym{font-size:26pt;font-weight:800;line-height:1;color:var(--c)}
.cd .h{font-size:11.5pt;font-weight:800;color:var(--navy);margin:2.3mm 0 1.3mm}
.cd .d{font-size:9.2pt;color:var(--ink);line-height:1.45}
.small{font-size:9pt;color:var(--mute);margin-top:2.5mm}
.rows{border-top:1.6px solid var(--navy)}
.row{display:grid;grid-template-columns:30mm 1fr;align-items:center;gap:3mm;padding:3.3mm 1mm;border-bottom:1px solid var(--line)}
.row .m{display:flex;align-items:center;gap:2mm;font-size:10.3pt;font-weight:700;color:var(--navy)}
.row .m span{display:inline-flex;width:8mm;height:8mm;border-radius:2mm;background:var(--cs);color:var(--c);font-weight:800;font-size:12pt;align-items:center;justify-content:center}
.row .a{font-size:10.6pt;line-height:1.45}
.res{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.res div{border-radius:3.5mm;padding:4mm;background:var(--cs)}
.res b{display:block;font-size:11.5pt;color:var(--c);margin-bottom:1.3mm}
.res p{font-size:9.6pt;line-height:1.5}
table.case{width:100%;border-collapse:collapse;font-size:9.4pt}
table.case th{font-size:8.6pt;color:var(--sub);font-weight:700;text-align:left;padding:2mm 2.5mm;border-bottom:1.5px solid var(--navy)}
table.case td{padding:2.3mm 2.5mm;border-bottom:1px solid var(--line);line-height:1.4}
table.case td.q{font-weight:800;color:var(--navy);width:10mm}
table.case td.mk{width:18mm;white-space:nowrap}
.mk span{display:inline-block;min-width:6.5mm;text-align:center;font-weight:800;border-radius:1.5mm;padding:.5mm 1.5mm;margin-right:1mm;font-size:9.6pt}
.mk .O{background:var(--o-soft);color:var(--o)} .mk .T{background:var(--t-soft);color:var(--t)}
.mk .X{background:var(--x-soft);color:var(--x)} .mk .S{background:var(--s-soft);color:var(--s)}
.casehead{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2mm;font-size:10pt;font-weight:700;color:var(--navy)}
.casehead span{font-weight:500;color:var(--sub)}
.casehead em{font-style:normal;font-size:8.3pt;color:var(--mute);font-weight:500}
.caseend{margin-top:2.5mm;font-size:9.6pt;background:var(--cs);border-radius:2.5mm;padding:3mm 4mm;line-height:1.5}
.src{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.src div{border-radius:3.5mm;background:var(--cs);padding:4.5mm 3mm;text-align:center;font-size:11pt;font-weight:800;color:var(--navy)}
.src small{display:block;font-size:8.8pt;font-weight:500;color:var(--sub);margin-top:1mm}
.ex{display:grid;grid-template-columns:1fr 10mm 1fr;align-items:stretch}
.ex .q{border-radius:4mm;padding:5mm;border:1.2px solid var(--line)}
.ex .q.b{border:1.6px solid var(--c);background:var(--cs)}
.ex .l{font-size:8.6pt;font-weight:800;color:var(--mute);margin-bottom:1.5mm}
.ex .q.b .l{color:var(--c)}
.ex .t{font-size:11.5pt;font-weight:700;color:var(--navy);line-height:1.5}
.ex .t u{text-decoration:none;box-shadow:inset 0 -2mm 0 #ffd88a}
.ex .ar{display:flex;align-items:center;justify-content:center;color:#b5bfcf;font-size:16pt;font-weight:700}
.exn{margin-top:2.5mm;font-size:9.8pt;color:var(--sub)}
.mix{display:grid;grid-template-columns:1fr 12mm 1fr;align-items:center}
.mix .bx{border-radius:4mm;background:var(--soft);padding:4.5mm}
.mix .l{font-size:8.8pt;font-weight:800;color:var(--sub);margin-bottom:2.5mm}
.mix .tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5mm}
.mix .tiles span{height:8mm;border-radius:1.8mm;display:flex;align-items:center;justify-content:center;font-size:8.8pt;font-weight:800;color:#fff}
.ta{background:#2f6df6}.tb{background:#159a5b}.tc{background:#d98a00}
.mix .ar{display:flex;align-items:center;justify-content:center;color:#b5bfcf;font-size:16pt;font-weight:700}
.chips3{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.chip{border-radius:3.5mm;padding:4mm 4.2mm;background:var(--cs);display:flex;gap:3mm;align-items:center}
.chip .k{flex:none;width:8mm;height:8mm;border-radius:2mm;background:var(--c);color:#fff;font-weight:800;font-size:10pt;display:flex;align-items:center;justify-content:center}
.chip .h{font-size:10.8pt;font-weight:700;color:var(--navy)}
.chip .d{font-size:8.9pt;color:var(--sub);margin-top:.4mm}
.cause{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.ca{border-radius:4mm;padding:4.5mm 4mm;background:var(--cs)}
.ca svg{width:9mm;height:9mm;display:block;margin-bottom:2mm}
.ca .h{font-size:10.8pt;font-weight:800;color:var(--navy);margin-bottom:1.2mm}
.ca .m{font-size:8.9pt;color:var(--sub);line-height:1.45;margin-bottom:2.2mm;min-height:12.5mm}
.ca .nx{font-size:8.9pt;line-height:1.45;background:#fff;border-radius:2mm;padding:2mm 2.5mm}
.nextband{position:absolute;left:17mm;right:17mm;bottom:17mm;border-radius:3.5mm;background:var(--navy);color:#fff;padding:3.6mm 5.5mm;display:flex;align-items:center;gap:4mm;font-size:10.3pt}
.nextband .l{font-size:8.8pt;font-weight:800;color:#9dbbff;white-space:nowrap}
.nextband b{font-weight:800}
.ca .nx b{display:block;color:var(--c);font-size:8.2pt;margin-bottom:.4mm}
"""

BRAND = '<div><b>대치명인학원 미금캠퍼스</b><i>|</i>차의준 수학</div>'
FOOT = '<div class="foot"><span>차의준 수학 · 대치명인학원 미금캠퍼스</span><span>{n}</span></div>'

REG = [("복습", "c1"), ("EX 테스트", "c2"), ("스스로 채점", "c3"),
       ("다시 풀기", "c4"), ("강사 확인", "c5"), ("기록과 연결", "c6")]
EXM = [("학교 자료 분석", "c1"), ("조건·질문 바꾸기", "c4"), ("단원 섞기", "c5"),
       ("실전 모의고사", "c7"), ("원인별 보완", "c6")]

ICON = {
 "open": '<svg viewBox="0 0 32 32" fill="none" stroke="#2f6df6" stroke-width="2" stroke-linejoin="round"><path d="M16 9c-3-2.2-7-2.6-11-2v17c4-.6 8-.2 11 2 3-2.2 7-2.6 11-2V7c-4-.6-8-.2-11 2z"/><path d="M16 9v17"/></svg>',
 "closed": '<svg viewBox="0 0 32 32" fill="none" stroke="#4f46e5" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><rect x="7" y="4" width="18" height="24" rx="2"/><path d="M11 4v24"/><path d="M15 11h6M15 16h6"/></svg>',
 "bulb": '<svg viewBox="0 0 40 40" fill="none" stroke="#2f6df6" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6a10 10 0 0 0-6 18v4h12v-4A10 10 0 0 0 20 6z"/><path d="M15 33h10"/></svg>',
 "pen": '<svg viewBox="0 0 40 40" fill="none" stroke="#0f8f8a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 32l4-1 17-17-3-3-17 17z"/><path d="M23 14l3 3"/><path d="M26 32h7"/></svg>',
 "lens": '<svg viewBox="0 0 40 40" fill="none" stroke="#d98a00" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="18" r="9"/><path d="M25 25l8 8"/></svg>',
 "calc": '<svg viewBox="0 0 40 40" fill="none" stroke="#7a4fd6" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="5" width="22" height="30" rx="3"/><path d="M14 12h12M14 19h4M22 19h4M14 26h4M22 26h4"/></svg>',
}


def track(steps, cur):
    out = []
    for i, (name, c) in enumerate(steps, 1):
        cls = "on" if i == cur else ("done" if i < cur else "")
        out.append(f'<span class="{c} {cls}">{i} {name}</span>')
    return '<div class="track">' + "".join(out) + "</div>"


def step_page(n, section, steps, idx, lead, does, why, know, extra_title, extra_html):
    nxt = next_text(section, steps, idx)
    name, c = steps[idx - 1]
    lis = "".join(f"<div><i>{i}</i><span>{d}</span></div>" for i, d in enumerate(does, 1))
    return f"""
<section class="page {c}">
  <div class="meta">{BRAND}<div class="tag">클리닉 설명서 · {section}</div></div>
  {track(steps, idx)}
  <div class="shead"><div class="big">{idx}</div><div>
    <div class="k">{section} · {idx}단계</div><h1>{name}</h1>
    <div class="lead">{lead}</div></div></div>
  <div class="lab">이렇게 합니다</div>
  <div class="dolist">{lis}</div>
  <div class="wk"><div class="w"><div class="qq"><span class="bq">Q</span>왜 하나요?</div><div class="aa"><span class="ba">A</span><p>{why}</p></div></div><div class="k2"><div class="qq"><span class="bq">Q</span>무엇을 알 수 있나요?</div><div class="aa"><span class="ba">A</span><p>{know}</p></div></div></div>
  <div class="lab">{extra_title}</div>
  {extra_html}
  {nxt}
  {FOOT.format(n=n)}
</section>"""


NEXT = {
 "평소 수업": ["함께 푼 예제를 다시 떠올리는 단계", "도움 없이 혼자 풀어 보는 단계", "처음 푼 결과를 스스로 표시하는 단계",
            "틀린 문제를 스스로 고쳐 보는 단계", "강사가 확인하고 다음 할 일을 정하는 단계", "결과를 기록하고 다음 수업으로 잇는 단계"],
 "시험 기간": ["학교 시험 범위에서 핵심을 고르는 단계", "바뀐 조건에서도 쓸 수 있는지 연습하는 단계", "풀이 방법을 스스로 고르는 단계",
            "실제 시험처럼 풀어 보는 단계", "틀린 이유에 맞게 연습하는 단계"],
}
END = {"평소 수업": "기록한 내용은 <b>다음 EX 테스트</b>에서 다시 확인합니다. 클리닉은 이렇게 매 수업 반복됩니다.",
       "시험 기간": "보완한 내용은 <b>다음 모의고사</b>에서 다시 확인합니다. 같은 실수가 줄었는지 봅니다."}


def next_text(section, steps, idx):
    if idx < len(steps):
        nm = steps[idx][0]
        return f'<div class="nextband"><span class="l">다음 단계 ›</span><span><b>{idx+1}. {nm}</b> · {NEXT[section][idx]}</span></div>'
    return f'<div class="nextband"><span class="l">그다음은 ›</span><span>{END[section]}</span></div>'


pages = []

# ---------------- 평소 수업 : 개요 ----------------
flow_reg = "".join(
    f'<div class="step {c}"><div class="c">{i}</div><div class="h">{nm}</div></div>'
    for i, ((nm, c), d) in enumerate(zip(REG, [
        "함께 푼 예제<br>짧게 돌아보기", "교재 덮고<br>핵심 5문항", "O·△·X·S<br>표시",
        "틀린 문제<br>직접 수정", "준비된<br>순서대로", "다음 테스트에서<br>다시 확인"]), 1))
pages.append(f"""
<section class="page">
  <div class="meta">{BRAND}<div class="tag">클리닉 설명서 · 평소 수업</div></div>
  <div class="hero">
    <div class="kick">평소 수업과 클리닉</div>
    <h1>수업에서 배운 문제,<br><u>다음 시간에도 혼자</u> 풀 수 있을까요?</h1>
    <p>클리닉은 질문만 하는 시간이 아닙니다. <b>수업에서 함께 푼 교재 예제(EX)를<br>혼자 다시 풀어 보고, 막힌 곳을 찾아 다음 수업으로 연결하는 시간</b>입니다.</p>
  </div>
  <div class="sec">
    <div class="sh"><span class="n qb">Q</span><h2>왜 클리닉을 하나요?</h2></div>
    <div class="why3">
      <div class="wc"><div class="q">“</div><div class="h">수업 시간에 이해한 것과<br>다음에 혼자 푸는 것은<br>다를 수 있습니다.</div></div>
      <div class="wc"><div class="q">“</div><div class="h">설명을 듣고 고치는 것과<br>처음부터 혼자 푸는 것은<br>다릅니다.</div></div>
      <div class="wc"><div class="q">“</div><div class="h">틀린 문제는 매번 달라도<br>실수의 원인은<br>반복될 수 있습니다.</div></div>
    </div>
    <div class="so"><div class="l"><span class="ab">A</span>그래서</div><div class="t">매 수업 내용을 교재 없이 혼자 풀어 보고, 처음 결과를 남기고,<br>막힌 원인을 다음 수업과 다음 테스트로 이어 갑니다.</div></div>
  </div>
  <div class="sec">
    <div class="sh"><span class="n">1</span><h2>클리닉 한 회는 6단계입니다</h2></div>
    <div class="flow" style="grid-template-columns:repeat(6,1fr)">{flow_reg}</div>
  </div>
  <div class="sec">
    <div class="sh"><span class="n">2</span><h2>학년별 클리닉</h2><span class="r">월 · 수 · 금</span></div>
    <div class="grades">
      <div class="g c1"><div class="hd"><span class="nm">예비고1</span><span class="tm">10:00 – 13:00</span></div>
        <span class="when">수업 전 클리닉</span><div class="what">지난 수업 + 앞 단원 확인</div>
        <div class="why">며칠이 지나도 혼자 풀 수 있는지 봅니다.</div>
        <div class="fol">막힌 문제 → <b>당일 13~14시</b> 1:1 질의응답</div></div>
      <div class="g c5"><div class="hd"><span class="nm">예비고2</span><span class="tm">14:00 – 17:00</span></div>
        <span class="when">수업 후 클리닉</span><div class="what">오늘 수업 + 지난 수업 확인</div>
        <div class="why">방금 본 풀이를 기억해서 풀 수도 있어,<br>지난 수업 문제도 함께 냅니다.</div>
        <div class="fol">막힌 문제 → <b>다음 질의응답</b> 또는 화·목 맞춤수학</div></div>
    </div>
    <div class="note"><span>위 시간은 이용 가능 시간이며, 풀이를 마친 순서대로 검사받습니다.</span><span><b>1:1 질의응답</b> 월~금 13:00 – 14:00</span></div>
  </div>
  {FOOT.format(n=1)}
</section>""")

S = "평소 수업"
# 1 복습
pages.append(step_page(2, S, REG, 1,
    "수업에서 함께 푼 예제를<br><b>다시 떠올리는 단계</b>입니다.",
    ["교재를 펴고, 수업에서 함께 푼 예제(EX)를 봅니다.",
     "핵심 조건, 첫 식, 풀이 방향만 짧게 떠올립니다.",
     "예제를 전부 다시 풀어 제출하는 과제는 아닙니다."],
    "<b>테스트는 예제를 외웠는지가 아니라, 원리를 쓸 수 있는지 봅니다.</b> 그래서 풀이 방향을 먼저 정리합니다.",
    "<b>어떤 예제의 풀이 방향이 흐릿한지</b> 학생 스스로 먼저 알게 됩니다.",
    "복습 다음에는",
    f"""<div class="book">
      <div class="bx" style="background:var(--ac-soft)">{ICON['open']}<div><div class="h">교재를 펴고 복습</div><div class="d">함께 푼 예제를<br>짧게 돌아봅니다.</div></div></div>
      <div class="ar">›</div>
      <div class="bx" style="background:var(--in-soft)">{ICON['closed']}<div><div class="h">교재를 덮고 테스트</div><div class="d">도움 없이 혼자 풉니다.<br>(2단계)</div></div></div>
    </div>"""))

# 2 EX 테스트
pages.append(step_page(3, S, REG, 2,
    "배운 내용을 <b>도움 없이<br>혼자 풀어 보는 단계</b>입니다.",
    ["교재와 해설을 덮습니다.",
     "핵심 5문항을 약 15~20분 동안 혼자 풉니다.",
     "수업 예제에서 숫자·조건·질문을 조금 바꿔 내고, 어느 예제인지는 적지 않습니다."],
    "<b>수업 때 이해한 것과 혼자 푸는 것은 다르기 때문입니다.</b> 숫자·조건을 바꿔야 답을 기억한 건지, 원리를 아는 건지 구분됩니다.",
    "<b>도움 없이 혼자 해결할 수 있는 범위</b>가 드러납니다.",
    "숫자로 정리하면",
    """<div class="nums">
      <div><div class="v">10~20개</div><div class="t">한 수업에서<br>함께 푼 예제</div></div>
      <div><div class="v hl">5문항</div><div class="t">EX 테스트<br>문항 수</div></div>
      <div><div class="v hl">15~20분</div><div class="t">테스트<br>풀이 시간</div></div>
      <div><div class="v">최대 3시간</div><div class="t">클리닉<br>이용 가능 시간</div></div>
    </div>
    <div class="two" style="margin-top:3.5mm">
      <div class="mini"><div class="h">예비고1 문제 구성</div><div class="d">지난 수업 예제 + 앞 단원 누적 복습</div></div>
      <div class="mini"><div class="h">예비고2 문제 구성</div><div class="d">오늘 수업 예제 + 지난 수업 예제</div></div>
    </div>"""))

# 3 스스로 채점
pages.append(step_page(4, S, REG, 3,
    "처음 푼 결과를<br><b>스스로 표시하는 단계</b>입니다.",
    ["정답을 확인합니다.",
     "문항마다 O·△·X 중 하나를 표시합니다.",
     "계산이나 문제를 잘못 읽은 실수가 있으면 S를 덧붙입니다."],
    "<b>같은 정답이라도 혼자 푼 것과 힌트를 보고 푼 것은 다르기 때문입니다.</b> 이 차이를 표시해야 다음 할 일이 정해집니다.",
    "<b>혼자 풀었는지, 힌트에 기댔는지, 실수였는지</b> 문항별로 구분됩니다.",
    "표시는 이렇게 합니다",
    """<div class="cards">
      <div class="cd c3"><div class="sym">O</div><div class="h">혼자 해결</div><div class="d">힌트 없이 풀었고<br>이유를 말할 수 있음</div></div>
      <div class="cd c4"><div class="sym">△</div><div class="h">힌트 사용</div><div class="d">예제를 보고 풀었거나<br>이유가 분명하지 않음</div></div>
      <div class="cd c7"><div class="sym">X</div><div class="h">보완 필요</div><div class="d">시작하지 못했거나<br>개념을 잘못 적용함</div></div>
      <div class="cd c5"><div class="sym">S</div><div class="h">실수</div><div class="d">부호·숫자 옮기기,<br>구할 값 잘못 읽음</div></div>
    </div>
    <div class="small">※ S는 O·△·X에 덧붙이는 표시입니다. 예) 풀이는 맞는데 계산하다 부호를 틀리면 O+S</div>"""))

# 4 다시 풀기
pages.append(step_page(5, S, REG, 4,
    "틀린 문제를<br><b>스스로 고쳐 보는 단계</b>입니다.",
    ["처음 흔적은 지우지 않고, 다른 색으로 고칩니다.",
     "힌트가 필요했던 문제는 예제를 잠깐 본 뒤, 교재를 덮고 다시 풉니다.",
     "시작하지 못한 문제는 기본 개념부터 다시 봅니다."],
    "<b>설명을 듣고 이해한 것만으로는 다음에 혼자 푼다고 볼 수 없기 때문입니다.</b> 직접 다시 풀어 봐야 합니다.",
    "<b>혼자 고칠 수 있는 오류인지, 개념부터 다시 봐야 하는지</b> 구분됩니다.",
    "표시별로 다시 풀기",
    """<div class="rows">
      <div class="row c4"><div class="m"><span>△</span>힌트 사용</div><div class="a">교재를 덮고 다시 풀고, 다음 회차에 비슷한 문제로 다시 확인합니다.</div></div>
      <div class="row c7"><div class="m"><span>X</span>보완 필요</div><div class="a">해당 예제와 기본 개념을 복습한 뒤, 새 문제로 확인합니다.</div></div>
      <div class="row c5"><div class="m"><span>S</span>실수</div><div class="a">처음 어긋난 줄을 찾아 고치고, 다른 문제에서도 반복되는지 봅니다.</div></div>
    </div>"""))

# 5 강사 확인
pages.append(step_page(6, S, REG, 5,
    "강사가 풀이를 확인하고<br><b>다음 할 일을 정하는 단계</b>입니다.",
    ["준비를 마친 순서대로 검사를 받습니다. 기다리는 동안은 개인 학습을 합니다.",
     "강사가 기록 카드, 풀이 흔적, 수정 결과를 확인합니다.",
     "필요한 경우 “왜 이 식을 세웠나요?”처럼 짧게 질문합니다."],
    "<b>학생이 스스로 한 표시는 정확하지 않을 수 있기 때문입니다.</b> ‘실수였어요’라는 말만으로 이해했다고 보지 않습니다.",
    "<b>정말 이해했는지, 설명이 더 필요한지</b> 강사가 판단합니다.",
    "확인 후에는",
    """<div class="res">
      <div class="c3"><b>통과</b><p>남은 시간은 개인 학습과<br>부교재 풀이를 이어 갑니다.</p></div>
      <div class="c4"><b>재도전</b><p>다시 연습한 뒤<br>검사를 다시 받습니다.</p></div>
      <div class="c5"><b>질문 연결</b><p>짧은 검사로 어려운 내용은<br>1:1 질의응답에서 다룹니다.</p></div>
    </div>"""))

# 6 기록과 연결
pages.append(step_page(7, S, REG, 6,
    "결과를 기록하고<br><b>다음 수업으로 잇는 단계</b>입니다.",
    ["처음 표시와 최종 결과를 따로 기록합니다. 다시 풀어 맞혀도 처음 표시는 바꾸지 않습니다.",
     "막힌 예제와 반복되는 실수를 학생별로 모읍니다.",
     "다음 EX 테스트에서 숫자와 조건이 다른 문제로 다시 확인합니다."],
    "<b>틀린 문제는 매번 달라도 원인은 반복될 수 있기 때문입니다.</b> 기록해 두어야 다음 수업에서 다시 확인할 수 있습니다.",
    "<b>다음에 혼자 풀게 되었는지, 같은 실수가 반복되는지</b> 이어서 볼 수 있습니다.",
    "예시로 보면",
    """<div class="casehead"><div>학생 가 <span>· 지난 수업 ‘합성함수’ EX 테스트</span></div><em>설명용 가상 사례</em></div>
    <table class="case">
      <tr><th>문항</th><th>처음 표시</th><th>상황</th><th>다음에 할 일</th></tr>
      <tr><td class="q">2</td><td class="mk"><span class="O">O</span><span class="S">S</span></td><td>식은 맞게 세웠는데, 계산하다 부호를 틀림</td><td>부호가 틀린 줄을 찾아 다시 계산</td></tr>
      <tr><td class="q">3</td><td class="mk"><span class="T">△</span></td><td>어느 함수를 먼저 쓰는지 예제를 보고 떠올림</td><td>교재를 덮고 순서를 혼자 판단하는지 확인</td></tr>
      <tr><td class="q">4</td><td class="mk"><span class="X">X</span></td><td>역함수 조건을 식으로 옮기지 못함</td><td>개념을 다시 설명하고 새 문제로 확인</td></tr>
    </table>
    <div class="caseend">→ 그날 모두 고쳐도 <b>3번의 힌트, 4번의 막힘은 기록에 남기고</b>, 다음 테스트에서 다시 확인합니다.</div>"""))

# ---------------- 시험 기간 : 개요 ----------------
flow_ex = "".join(
    f'<div class="step {c}"><div class="c">{i}</div><div class="h">{nm}</div></div>'
    for i, ((nm, c), d) in enumerate(zip(EXM, [
        "교과서·학교 프린트<br>·부교재", "숫자·조건·질문이<br>달라진 문제", "순서를 섞어<br>방법 스스로 고르기",
        "처음 보는 전 범위<br>학교 시험 시간대로", "틀린 이유에 맞춰<br>다시 연습"]), 1))
pages.append(f"""
<section class="page">
  <div class="meta">{BRAND}<div class="tag">클리닉 설명서 · 시험 기간</div></div>
  <div class="hero">
    <div class="kick">시험 기간 수업과 클리닉</div>
    <h1>여러 단원이 섞여도,<br><u>제한 시간 안에</u> 풀 수 있을까요?</h1>
    <p>시험 기간에는 <b>수업과 클리닉의 목적이 달라집니다.</b> 쉬운 문제에서 어려운 문제로<br>바뀌는 것이 아니라, 확인하는 질문 자체가 바뀝니다.</p>
  </div>
  <div class="sec">
    <div class="sh"><span class="n qb">Q</span><h2>무엇이 달라지나요?</h2></div>
    <div class="shift">
      <div class="bx n"><div class="l">평소</div><div class="t">배운 개념을<br>다음 시간에도 혼자 풀 수 있는가</div></div>
      <div class="ar">›</div>
      <div class="bx e"><div class="l">시험 기간</div><div class="t">단원이 섞이고 질문이 바뀌어도<br>시간 안에 정확히 풀 수 있는가</div></div>
    </div>
  </div>
  <div class="sec">
    <div class="sh"><span class="n">1</span><h2>시험 대비는 5단계입니다</h2></div>
    <div class="flow" style="grid-template-columns:repeat(5,1fr)">{flow_ex}</div>
    <div class="groups" style="grid-template-columns:3fr 2fr">
      <div style="background:var(--soft);color:var(--navy)">정규 수업에서 (1~3단계)</div>
      <div style="background:var(--navy);color:#fff">클리닉에서 (4~5단계)</div>
    </div>
  </div>
  <div class="callout">
    <div class="h">평소에는 실력을,<br>시험 기간에는 점수를</div>
    <div class="d">평소 클리닉에서 혼자 푸는 힘을 확인하고,<br>시험 기간에는 그 힘을 <b>제한 시간 안의 정확한 풀이</b>로 연결합니다.</div>
  </div>
  {FOOT.format(n=8)}
</section>""")

S = "시험 기간"
pages.append(step_page(9, S, EXM, 1,
    "학교 시험 범위를 분석해<br><b>핵심을 고르는 단계</b>입니다.",
    ["교과서 본문, 예제, 증명, 단원 마무리 문제를 점검합니다.",
     "학교 프린트와 부교재를 학생이 스스로 풀어 봅니다.",
     "학교별로 강조하는 표현과 문항 구조를 수업에 반영합니다."],
    "<b>학교마다 시험 범위와 강조하는 표현, 문항 구조가 다르기 때문입니다.</b> 그 학교에 맞춰 준비해야 합니다.",
    "<b>학교 자료 중 아직 혼자 풀지 못하는 부분</b>이 드러납니다.",
    "분석하는 자료",
    """<div class="src">
      <div>교과서<small>본문 · 예제 · 증명</small></div>
      <div>단원 마무리<small>교과서 문제</small></div>
      <div>학교 프린트<small>수업 자료</small></div>
      <div>부교재<small>학교 지정 교재</small></div>
    </div>"""))

pages.append(step_page(10, S, EXM, 2,
    "같은 원리를 바뀐 조건에서도<br><b>쓸 수 있는지 연습하는 단계</b>입니다.",
    ["같은 원리를 다른 숫자로 풀어 봅니다.",
     "조건이나 질문을 바꿔, 풀이가 어떻게 달라지는지 비교합니다.",
     "처음 보는 조건에서 필요한 정보를 찾고 첫 식을 세우는 연습을 합니다."],
    "<b>시험에는 연습한 문제가 그대로 나오지 않기 때문입니다.</b> 같은 문제를 반복하기보다 바뀐 조건에 대응하는 연습이 필요합니다.",
    "<b>조건이 바뀌어도 풀이를 고쳐 쓸 수 있는지</b> 확인됩니다.",
    "예를 들면",
    """<div class="ex">
      <div class="q"><div class="l">익숙한 문제</div><div class="t">조건을 만족하는<br>정수의 <u>합</u>을 구하시오.</div></div>
      <div class="ar">›</div>
      <div class="q b"><div class="l">질문이 바뀐 문제</div><div class="t">조건을 만족하는<br>정수의 <u>개수</u>를 구하시오.</div></div>
    </div>
    <div class="exn">과정이 같아 보여도 구하는 값이 다릅니다. 무엇을 구하는지 끝까지 확인하는 연습을 합니다.</div>"""))

pages.append(step_page(11, S, EXM, 3,
    "단원과 순서를 섞어<br><b>풀이 방법을 스스로 고르는 단계</b>입니다.",
    ["여러 단원의 문제를 섞어서 냅니다.",
     "단원 제목이나 문제 순서가 힌트가 되지 않게 합니다.",
     "어떤 개념을 쓸지 학생이 스스로 정합니다."],
    "<b>실제 시험은 단원 순서대로 나오지 않기 때문입니다.</b> 단원 제목이 힌트가 되면 어떤 개념을 쓸지 판단하는 연습이 되지 않습니다.",
    "<b>어떤 개념을 쓸지 스스로 판단하는지</b> 확인됩니다.",
    "이렇게 섞습니다",
    """<div class="mix">
      <div class="bx"><div class="l">단원별 연습</div><div class="tiles">
        <span class="ta">A</span><span class="ta">A</span><span class="ta">A</span>
        <span class="tb">B</span><span class="tb">B</span><span class="tb">B</span>
        <span class="tc">C</span><span class="tc">C</span><span class="tc">C</span></div></div>
      <div class="ar">›</div>
      <div class="bx"><div class="l">섞어서 연습</div><div class="tiles">
        <span class="tb">B</span><span class="ta">A</span><span class="tc">C</span>
        <span class="ta">A</span><span class="tc">C</span><span class="tb">B</span>
        <span class="tc">C</span><span class="tb">B</span><span class="ta">A</span></div></div>
    </div>
    <div class="exn">A·B·C는 서로 다른 단원입니다. 순서가 섞이면 ‘이 문제에 어떤 개념을 쓸지’부터 스스로 판단해야 합니다.</div>"""))

pages.append(step_page(12, S, EXM, 4,
    "처음 보는 문제로<br><b>실제 시험처럼 풀어 보는 단계</b>입니다.",
    ["연습하지 않은, 처음 보는 전 범위 문제를 풉니다.",
     "시간은 실제 학교 시험에 맞춥니다.",
     "처음 받은 점수는 그대로 기록합니다. 계산 실수도 틀린 문제로 봅니다."],
    "<b>익숙한 프린트를 잘 푼 결과만으로는 실전 실력을 알 수 없기 때문입니다.</b> 낯선 문제에서의 판단과 시험 운영은 따로 확인해야 합니다.",
    "<b>낯선 문제에서의 판단력과 시간 운영</b>이 드러납니다.",
    "모의고사에서 함께 점검합니다",
    """<div class="chips3">
      <div class="chip"><div class="k">1</div><div><div class="h">풀이 순서</div><div class="d">무엇부터 풀었는가</div></div></div>
      <div class="chip"><div class="k">2</div><div><div class="h">넘길 문제</div><div class="d">어디서 오래 머물렀는가</div></div></div>
      <div class="chip"><div class="k">3</div><div><div class="h">마지막 검산</div><div class="d">답 옮기기까지 확인했는가</div></div></div>
    </div>
    <div class="small">결과는 한 번이 아니라, 처음 보는 평가 여러 회를 함께 보고 판단합니다.</div>"""))

pages.append(step_page(13, S, EXM, 5,
    "틀린 이유를 찾아<br><b>그에 맞게 연습하는 단계</b>입니다.",
    ["어디서 처음 잘못 판단했는지 찾습니다.",
     "틀린 이유에 맞는 연습을 따로 합니다.",
     "다음 모의고사에서 같은 실수가 줄었는지 확인합니다."],
    "<b>같은 오답이라도 원인이 다르면 고치는 방법도 다르기 때문입니다.</b> 원인을 모른 채 문제만 더 풀면 같은 실수가 남을 수 있습니다.",
    "<b>문제는 달라도 같은 원인으로 틀리는지</b> 확인됩니다.",
    "대표적인 틀린 이유와 연습",
    f"""<div class="cause">
      <div class="ca c1">{ICON['bulb']}<div class="h">개념이 헷갈림</div><div class="m">정의나 공식이 언제 쓰이는지 설명하지 못함</div><div class="nx"><b>연습</b>뜻 확인, 예·반례,<br>기본 문제</div></div>
      <div class="ca c6">{ICON['pen']}<div class="h">시작이 막힘</div><div class="m">개념은 아는데 첫 식을 세우지 못함</div><div class="nx"><b>연습</b>조건을 그림·표·식으로<br>옮겨 첫 식 세우기</div></div>
      <div class="ca c4">{ICON['lens']}<div class="h">구할 값을 놓침</div><div class="m">숫자를 잘못 읽거나 개수를 묻는데 합을 구함</div><div class="nx"><b>연습</b>마지막 문장과<br>내 답 대조하기</div></div>
      <div class="ca c5">{ICON['calc']}<div class="h">계산이 어긋남</div><div class="m">식은 맞는데 부호·전개·수 계산이 틀어짐</div><div class="nx"><b>연습</b>처음 틀린 줄 찾기,<br>대입해서 확인</div></div>
    </div>
    <div class="small">이 밖에 조건을 거꾸로 읽은 경우, 경우를 빠뜨린 경우, 답을 잘못 옮긴 경우도 따로 살핍니다.</div>"""))

html = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>차의준 수학 · 클리닉 설명서</title>
<style>{CSS}</style></head><body>
{''.join(pages)}
</body></html>
"""
with open(os.path.join(HERE, "guide.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("pages:", len(pages))
