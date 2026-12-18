"""Bespoke lettering, sprite art and CSS for the profile."""
CORAL='#ff796b'
BLUE='#78eff8'
PAPER='#ffddd1'
PINK='#ff82b5'
GOLD='#ffd477'
LILAC='#9ebeff'
LINE='#6e3d48'
MUTED='#cc9da1'
# Cut lettering in a twelve-unit cap height.
FONT={
'A':'M0 12V5L5 0H10V12H7V8H3V10ZM3 5.5H7V2.4H6Z',
'K':'M0 2L3 0V5L8 0H11L5 6L11 12H7L3 8V12H0Z',
'R':'M0 12V3L3 0H10V5L7 8L11 12H7L3 8V12ZM3 5H6L7 4V2.5H4.5L3 4Z',
'U':'M0 0H3V9H6L7 8V2L10 0V9L7 12H0Z',
'D':'M0 0H7L10 3V9L7 12H0ZM3 3V9H6L7 8V4L6 3Z',
'E':'M0 3L3 0H10L8 2.6H3V4.8H10L8 7.3H3V9.3H10L8 12H0Z',
'S':'M3 0H11L8.5 2.6H3V4.6H10V9L7 12H0L2.6 9.4H7V7.3H0V3Z',
'-':'M1 5H9L7 7.5H0Z',
'P':'M0 12V3L3 0H10V5L7 8H3V10ZM3 5.4H6L7 4.4V2.6H4.5L3 4Z',
'O':'M0 3L3 0H10V9L7 12H0ZM3 4V9.3H6L7 8.3V2.7H4.3Z',
'F':'M0 3L3 0H10L8 2.7H3V5H10L8 7.6H3V10L0 12Z',
'I':'M0 2L3 0V10L0 12Z',
'L':'M0 2L3 0V9.3H10L7.3 12H0Z',
'T':'M0 2.8L2.8 0H11V2.8H7V10L4 12V2.8Z',
'C':'M0 3L3 0H10L8 2.7H4L3 4V9.2H10L7.2 12H0Z',
'V':'M0 0H3V6.3L5 8.7 7 6.3V2L10 0V7L6 12H4L0 7Z',
'Y':'M0 0H3V3L5.5 6 8 3V0H11V4L7 8V10L4 12V8L0 4Z',
'J':'M7 2L10 0V9L7 12H0V7H3V9.2H6L7 8Z',
}
def word(s,x,y,h):
    out=[f'<g transform="translate({x} {y}) scale({h/12:.5f}) skewX(-4)" fill="{CORAL}" fill-rule="evenodd" aria-label="{s}">']
    xx=0
    for ch in s:
        out.append(f'<path transform="translate({xx})" d="{FONT[ch]}"/>')
        xx+=5.5 if ch=='I' else 11 if ch=='-' else 12.4
    return ''.join(out)+'</g>'


DEFS="""<defs>
<linearGradient id="case" x1="0" y1="0" x2=".95" y2="1"><stop stop-color="#311b26"/><stop offset=".5" stop-color="#1c151e"/><stop offset="1" stop-color="#24151e"/></linearGradient>
<linearGradient id="shade"><stop stop-color="#220f1a"/><stop offset=".43" stop-color="#3a1425" stop-opacity=".95"/><stop offset=".72" stop-color="#25131e" stop-opacity=".24"/><stop offset="1" stop-color="#172032" stop-opacity=".22"/></linearGradient>
<linearGradient id="fade" x2="0" y2="1"><stop stop-color="#1a101b" stop-opacity="0"/><stop offset="1" stop-color="#1a101b"/></linearGradient>
<linearGradient id="rail" x2="0" y2="1"><stop stop-color="#ff846e"/><stop offset=".45" stop-color="#f35e52"/><stop offset="1" stop-color="#c34946"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 1H4" stroke="#090510" opacity=".13"/></pattern>
<pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M0 10L10 0" stroke="#ffd2b8" stroke-width=".65" opacity=".065"/></pattern>
<pattern id="rains" width="139" height="94" patternUnits="userSpaceOnUse"><path d="M10 9v16m60 45v5m-30-35v12m82-41v8m-22 46v10" stroke="#aadcff" opacity=".36"/></pattern>
<pattern id="rule" width="19" height="6" patternUnits="userSpaceOnUse"><path d="M1 0V6" stroke="#b76366"/></pattern>
<radialGradient id="bloom"><stop stop-color="white" stop-opacity=".09"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>
</defs>
<style>
@keyframes fall {to{transform:translateY(94px)}}
@keyframes wink {0%,43%,46%,100%{transform:scaleY(1)}44%,45%{transform:scaleY(.09)}}
@keyframes cursor {0%,55%{opacity:1}56%,100%{opacity:0}}
@keyframes glint {0%,100%{opacity:.45}50%{opacity:1}}
@keyframes scanline {0%,100%{opacity:0}10%,88%{opacity:.35}100%{transform:translateY(98px)}}
@media(prefers-reduced-motion:no-preference){
.rain{animation:fall 2.1s linear infinite}
.eyes{animation:wink 7s ease-in-out infinite}
.caret{animation:cursor 1.65s steps(1) infinite}
.light{animation:glint 4.5s ease-in-out infinite}
.sweep{animation:scanline 10s linear infinite}
}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""

# A square ink portrait with an independent blinking layer.
CAT="""<path fill="#f6535b" d="M0 0H100V100H0Z"/>
<path fill="#aa173c" d="M0 35L35 0H57L0 58ZM100 34V77L77 100H34Z"/>
<path d="M0 11H47M0 15H32M76 94H100" stroke="#ff9a81" stroke-width=".7"/>
<path fill="#162333" d="M8 100L18 80 6 55 15 40 12 3 42 23 63 20 90 2 86 41 97 56 87 80 97 100Z"/>
<path fill="#080915" d="M2 100L22 80 9 69 15 68 7 59 14 45 18 41 13 7 43 26 62 22 87 6 83 41 94 58 87 64 92 66 79 79 99 100Z"/>
<path fill="#67314a" d="M19 17L36 29 24 37ZM81 15L69 27 79 36Z"/>
<path fill="#176672" d="M16 12L41 26 36 27 19 18 22 39 15 44 19 34ZM9 58L21 42 31 38 24 42 20 49ZM7 99L22 82 37 91 24 88Z"/>
<path fill="#cc4165" d="M87 10L83 42 94 57 86 51 89 57 81 48 80 29Z"/>
<path d="M26 41L40 45 30 40ZM60 43L76 38 69 39Z" fill="#475371"/>
<g transform="translate(0 55)">
<g class="eyes">
<path fill="#4ff9e5" d="M21-7Q40-10 43 7Q25 12 21-7ZM57 6Q60-10 79-9Q75 10 57 6Z"/>
<path d="M31-8Q36-6 34 7Q29 4 31-8ZM67-8Q71-5 69 6Q65 2 67-8Z" fill="#0b1823"/>
<path fill="#eefffe" d="M26-6h4v4h-4Zm37-1h4v4h-4Z"/>
</g></g>
<path d="M46 68L51 72 55 67Z" fill="#fb8892"/>
<path fill="none" stroke="#8a7188" stroke-width="1.2" d="M51 71q-1 6-6 4m6-4q1 6 6 3M33 68L6 64m27 7L8 75m58-7 29-6m-28 9 28 3"/>
<path fill="#852f4f" d="M28 84Q54 94 78 83L75 90Q53 98 29 91Z"/>
<path fill="#ffce84" d="M49 92h6v6h-6Z"/>
<path fill="url(#scan)" d="M0 0H100V100H0Z"/>
<path class="sweep" d="M0 0H100" stroke="#fff6de" stroke-width="1.5" opacity="0"/>
"""

# Original 24-unit glyphs. The grid and the section key share the same palette.
ICONS={
'python':'<path d="M5 10V5Q5 2 10 2H14Q18 2 18 6V11H8Q4 11 4 16H2V9H14"/><path d="M19 14V19Q19 22 14 22H10Q6 22 6 18V13H16Q20 13 20 8H22V15H10"/><path stroke="white" d="M9 5h1m4 14h1"/>',
'js':'<path fill="currentColor" opacity=".25" d="M2 2h20v20H2z"/><path d="M2 2H22V22H2ZM10 9v7q0 4-4 1M19 10q-5-3-5 1c0 3 6 2 5 6q-1 3-6 0"/>',
'code':'<path d="M8 5l-6 7 6 7m8-14 6 7-6 7M14 2l-4 20"/>',
'react':'<ellipse cx="12" cy="12" rx="11" ry="4"/><ellipse cx="12" cy="12" rx="11" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="11" ry="4" transform="rotate(-60 12 12)"/><circle cx="12" cy="12" r="1" fill="currentColor"/>',
'node':'<path d="M12 1L22 7V17L12 23 2 17V7ZM8 16V8L16 16V8"/>',
'db':'<ellipse cx="12" cy="5" rx="9" ry="3.3"/><path d="M3 5v14c0 4 18 4 18 0V5M3 12c0 4 18 4 18 0"/>',
'git':'<path d="M6 8V17M18 8v1q0 4-5 4H9q-3 0-3 4"/><circle cx="6" cy="5" r="3"/><circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/>',
'crt':'<path d="M2 3H22V18H2ZM8 22H16M12 18V22M6 8l3 2-3 2m6 0h4"/><path d="M4 5H20V16H4Z" stroke="none" fill="currentColor" opacity=".18"/>',
'bot':'<path d="M4 7h16v12H4ZM1 11v4m22-4v4M12 7V3m-2 0h4M8 12v2m8-2v2M8 21h8"/>',
'pen':'<path d="M3 21L6 11 16 2 22 8 13 18ZM13 5l6 6M3 21l7-7"/><circle cx="11" cy="13" r="1.2"/>',
'film':'<path d="M1 4H23V20H1ZM5 5V19M19 5v14M1 9h4m-4 6h4m14-6h4m-4 6h4"/><path d="M10 9v6l5-3Z" fill="currentColor"/>',
'game':'<path d="M8 5h8q4 0 5 5l2 8q-1 5-7-2H8q-6 7-7 2l2-8q1-5 5-5ZM5 11h5m-2.5-2.5v5M16 12h.5M18 9h.5"/>',
'home':'<path fill="currentColor" stroke="none" d="M2 2h8v8H2Zm12 0h8v8h-8ZM2 14h8v8H2Zm16-1 5 5-5 5-5-5Z"/>',
'pulse':'<path d="M1 12h6l3-9 4 18 3-9h6"/>',
'folder':'<path d="M1 5h8l3 3h10v12H1ZM2 12h21l-3 8H1"/>',
'book':'<path d="M5 2h16v20H5ZM2 6h5M2 12h5M2 18h5M11 8h6m-6 4h4"/>'}


def icon(name,x,y,size,c):
    return (f'<g transform="translate({x-size/2:g} {y-size/2:g}) scale({size/24:.4f})" '
            f'color="{c}" fill="none" stroke="currentColor" stroke-width="1.75" '
            f'stroke-linejoin="round" stroke-linecap="round">{ICONS[name]}</g>')
