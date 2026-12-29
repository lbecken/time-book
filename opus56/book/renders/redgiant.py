# The Sun as a red giant, with the burnt Earth crossing it. redgiant.py out.png W H   (numpy only)
import sys, numpy as np; from PIL import Image
out, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); rg = np.random.default_rng(5)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u = xx/W; v = yy/W; cx, cy, R = .30, .86, .66; dx, dy = (u-cx)/R, (v-cy)/R; r = np.sqrt(dx*dx+dy*dy); ins = r < 1; z = np.sqrt(np.clip(1-r*r, 0, 1))
def vnoise(px, py, pz, seed):
    ix, iy, iz = np.floor(px).astype(np.int64), np.floor(py).astype(np.int64), np.floor(pz).astype(np.int64); fx, fy, fz = px-ix, py-iy, pz-iz; fx, fy, fz = [f*f*(3-2*f) for f in (fx, fy, fz)]; tab = np.random.default_rng(seed).random(8192).astype(np.float32)
    h = lambda a, b, c: tab[((a*73856093) ^ (b*19349663) ^ (c*83492791)) & 8191]; res = 0
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1): res = res + h(ix+i, iy+j, iz+k)*(fx if i else 1-fx)*(fy if j else 1-fy)*(fz if k else 1-fz)
    return res
def fbm(a, b, c, f, o, seed):
    s, amp, t = 0, 1, 0
    for i in range(o): s = s+amp*vnoise(a*f+17.3*i+40, b*f+5.1*i+40, c*f+9.7*i+40, seed+i); t += amp; amp *= .55; f *= 2.03
    return s/t
w1 = fbm(dx, dy, z, 2.6, 4, 1)-.5; w2 = fbm(dx, dy, z, 2.6, 4, 11)-.5; n = fbm(dx+.5*w1, dy+.5*w2, z, 4.2, 6, 21); cells = 1-np.abs(2*fbm(dx+.35*w2, dy+.35*w1, z, 5.5, 5, 41)-1); fil = np.clip((cells-.80)/.2, 0, 1)
mu = z; limb = .28+.72*mu**.55; I = np.clip((n-.30)*2.1, 0, 1.2)*limb*.85+.22*limb; I = I*(1-.55*fil)+.10*limb
def ramp(I):
    p = np.array([0, .18, .38, .60, .82, 1.1, 1.5]); c = np.array([[8, 1, 2], [92, 10, 6], [186, 34, 10], [236, 84, 18], [252, 150, 48], [255, 214, 120], [255, 246, 214]], float); return np.stack([np.interp(I, p, c[:, i]) for i in range(3)], -1)
disc = ramp(I*1.12); a = np.arctan2(dy, dx); tn = fbm(np.cos(a)*1.6, np.sin(a)*1.6, r*.9, 3.2, 5, 61); halo = np.exp(-(np.clip(r-1, 0, None))/(.035+.13*tn))*.95; bg = halo[..., None]*np.array([214, 54, 16])*(.55+.9*tn[..., None])+np.exp(-np.clip(r-1, 0, None)/.5)[..., None]*np.array([46, 8, 12])+np.array([7, 6, 16])
st = np.zeros((H, W)); k = int(W*H/5200); st[rg.integers(0, H, k), rg.integers(0, W, k)] = rg.random(k)**4*230; bg = bg+(st*np.clip(1-halo*2.2, 0, 1))[..., None]
e = np.clip((1-r)*R*W/2.2, 0, 1)[..., None]; img = disc*e+bg*(1-e)
ex, ey, er = .735, .555, .0125; q = np.hypot(u-ex, v-ey)/er; ea = np.clip((1-q)*er*W/1.4, 0, 1)[..., None]; qx, qy = (u-ex)/er, (v-ey)/er; lit = np.clip((-qx*.80+qy*.60)*1.0+np.sqrt(np.clip(1-q*q, 0, 1))*-.25, 0, 1); rock = .7+.6*fbm(qx, qy, qx*0, 2.2, 4, 90); earth = (lit*rock)[..., None]*np.array([255, 120, 52])+np.array([16, 7, 9]); img = img*(1-ea)+earth*ea
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(out)
