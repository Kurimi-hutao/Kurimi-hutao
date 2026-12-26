"""Two coherent free Gaussians. Run with Python 3.9+, no packages required."""
import cmath
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
K = 4.0
SIGMA = 1.0


def packet(x, t, k):
    # hbar = m = 1. At t=0, both packet centers coincide at x=0.
    z = 1 + 0.5j * t / SIGMA**2
    amplitude = (2 * math.pi * SIGMA**2)**(-0.25) / cmath.sqrt(z)
    return amplitude * cmath.exp(1j*(k*x - k*k*t/2) - (x-k*t)**2/(4*SIGMA**2*z))


def density(x, t):
    overlap = math.exp(-2 * (K*SIGMA)**2)
    return abs(packet(x,t,K) + packet(x,t,-K))**2 / (2 + 2*overlap)


def verify():
    for t in [-1.5, -0.6, 0, 0.6, 1.5]:
        integral = math.fsum(density(i/100, t) for i in range(-3000,3001))/100
        print(f"t = {t:5.2f}    integral = {integral:.12f}")
        assert abs(integral-1) < 1e-10
    for n in range(-4, 4):
        assert density((2*n+1)*math.pi/(2*K),0) < 1e-25
    print(f"central node spacing at t = 0: {math.pi/K:.6f}")


def curve(t):
    # Sample the center more finely, then simplify in screen coordinates.
    pts = [(i*0.8, -178*density(i/40,t)) for i in range(-400,401)]
    def thin(a,b):
        if b-a < 2:
            return [pts[a]]
        x,y=pts[a]
        slope=(pts[b][1]-y)/(pts[b][0]-x)
        err,j=max((abs(v-y-(u-x)*slope),i) for i,(u,v) in enumerate(pts[a+1:b],a+1))
        return thin(a,j)+thin(j,b) if err>0.24 else [pts[a]]
    return 'M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in thin(0,len(pts)-1)+[pts[-1]])


def draw():
    out = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="392" viewBox="0 0 1280 392" role="img" aria-labelledby="label">
<title id="label">Haoxuan Zhang · Two free Gaussian wave packets interfere and separate</title>
<defs>
<radialGradient id="bg" cx="74%" cy="50%" r="72%"><stop stop-color="#12385a"/><stop offset=".65" stop-color="#091c33"/><stop offset="1" stop-color="#071427"/></radialGradient>
<linearGradient id="line"><stop stop-color="#4a92c4" stop-opacity=".05"/><stop offset=".2" stop-color="#66cce8"/><stop offset=".51" stop-color="#c3fffa"/><stop offset=".8" stop-color="#64c4eb"/><stop offset="1" stop-color="#639ee8" stop-opacity=".12"/></linearGradient>
<linearGradient id="shade" x2="0" y2="1"><stop stop-color="#257f95"/><stop offset="1" stop-color="#0c213c"/></linearGradient>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".85" fill="#aedff6" opacity=".22"/></pattern>
<style>
@keyframes pass{0%,100%{stroke-opacity:0}5%{stroke-opacity:.96}13%,95%{stroke-opacity:0}}
.scan{animation:pass 8s linear infinite;stroke-opacity:0}
@media(prefers-reduced-motion:reduce){.scan{display:none}}
</style>
</defs>
<rect width="1280" height="392" rx="18" fill="url(#bg)"/>
<rect x="552" y="10" width="715" height="370" fill="url(#dots)"/>
<g font-family="Consolas,monospace" font-size="16" letter-spacing="2.5">
<path d="M58 69h29" stroke="#f4ae77" stroke-width="3"/>
<text x="102" y="75" fill="#bfe3f4">CHONGQING UNIVERSITY</text>
<text x="58" y="327" fill="#8ac6d9">PHYSICS  /  UNDERGRADUATE</text>
</g>
<text x="55" y="180" font-family="Georgia,Times New Roman,serif" font-size="73" letter-spacing="-2.2" fill="#f8f7ef">Haoxuan Zhang</text>
<text x="59" y="230" font-family="Arial,sans-serif" font-size="24" fill="#b3d4e9">Quantum information &amp; computational physics</text>
<g fill="#b2e2f3" font-size="17" font-family="Consolas,monospace">
<text x="1228" y="53" text-anchor="end">|ψ(x,t)|²</text>
</g>''']
    for i in range(53):
        t=(i-26)*1.45/26
        d=curve(t)
        # Only shade the area up to each baseline, keeping all later slices clear.
        out.append(f'<g transform="translate({960-i*1.95:.2f} {96+i*4.75:.2f})">')
        out.append(f'<defs><path id="p{i}" d="{d}"/></defs><use href="#p{i}" fill="url(#shade)" fill-opacity=".73" stroke="url(#line)" stroke-opacity="{.48+.46*math.exp(-t*t):.2f}" stroke-width="1.35"/>')
        out.append(f'<use href="#p{i}" class="scan" style="animation-delay:{i*0.14-8:.2f}s" fill="none" stroke="#ffbf84" stroke-width="2"/>')
        out.append('</g>')
    out.append('''<g fill="none" stroke="#88b7ca" opacity=".7"><path d="M657 357h398m-7-4 7 4-7 4M1171 257l-34 83m-1-9 1 9 7-6"/></g>
<g font-family="Georgia,serif" font-size="21" font-style="italic" fill="#c4e8ee"><text x="1066" y="363">x</text><text x="1153" y="341">t</text></g></svg>''')
    (ROOT/'assets'/'interference.svg').write_text('\n'.join(out)+'\n',encoding='utf-8')


if __name__ == '__main__':
    verify()
    draw()
