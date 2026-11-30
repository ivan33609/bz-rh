#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Riemann???zeta colour???phase plot (fixed version)

Features
--------
* Hue = arg ??(s)   (0 ??? 2?? ??? rainbow)
* Brightness = log10|??(s)|
* Critical line ?? = 1/2 drawn as a white dashed line
* First N non???trivial zeros plotted as red circles

Dependencies
------------
numpy, matplotlib, scipy, mpmath
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colors
from scipy import special
import mpmath as mp

# ----------------------------------------------------------------------
# 1.  Grid definition
# ----------------------------------------------------------------------
N_sigma = 800               # horizontal resolution
N_t     = 2000              # vertical resolution

sigma = np.linspace(-2.0, 2.0, N_sigma)          # Re(s)
t     = np.linspace(-30.0, 30.0, N_t)            # Im(s)

Sigma, T = np.meshgrid(sigma, t)                 # shape (N_t, N_sigma)
s = Sigma + 1j * T                               # complex argument

# ----------------------------------------------------------------------
# 2.  Evaluate ??(s)  (SciPy works in double precision ??? fine for a visual)
# ----------------------------------------------------------------------
zeta_vec = np.vectorize(lambda z: special.zeta(z, 1))
z = zeta_vec(s)          # complex array, shape (N_t, N_sigma)

# ----------------------------------------------------------------------
# 3.  Convert to HSV (Hue???Saturation???Value)
# ----------------------------------------------------------------------
# 3.1 Hue = argument mapped to [0,1]
arg = np.angle(z)                     # (-??, ??]
hue = (arg + np.pi) / (2.0 * np.pi)     # now in [0,1]

# 3.2 Value = brightness from log10|??|
mag = np.abs(z)
mag_floor = 1e-12                     # any value < 1e???12 becomes this floor
mag_clipped = np.where(mag < mag_floor, mag_floor, mag)
logmag = np.log10(mag_clipped)
vmin, vmax = -5.0, 2.0                # adjust contrast as needed
value = np.clip((logmag - vmin) / (vmax - vmin), 0.0, 1.0)

# 3.3 Saturation = 1 (full colour) everywhere
saturation = np.ones_like(hue)

hsv = np.stack([hue, saturation, value], axis=-1)   # (N_t, N_sigma, 3)
rgb = colors.hsv_to_rgb(hsv)                        # convert to RGB

# ----------------------------------------------------------------------
# 4.  Plotting
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 7), dpi=150)

ax.imshow(
    rgb,
    origin='lower',
    extent=[sigma.min(), sigma.max(), t.min(), t.max()],
    interpolation='bilinear'
)

# 4.1 Critical line ?? = 1/2 (fixed LaTeX fraction)
ax.axvline(0.5, color='white', ls='--', lw=1.5,
           label=r'Critical line $\sigma=\frac{1}{2}$')

# 4.2 Plot first N non???trivial zeros on the critical line
N_zeros = 30
mp.mp.dps = 30  # high precision for zero locations
zeros = [float(mp.zetazero(n).imag) for n in range(1, N_zeros + 1)]
zero_sigma = np.full(N_zeros, 0.5)  # all lie on ?? = 1/2
ax.plot(zero_sigma, zeros, 'o', markersize=4, color='red',
        label='First 30 non???trivial zeros')
ax.plot(zero_sigma, -np.array(zeros), 'o', markersize=4, color='red')

# 4.3 Labels, title, legend
ax.set_xlabel(r'Re$(s)=\sigma$', fontsize=12)
ax.set_ylabel(r'Im$(s)=t$', fontsize=12)
ax.set_title(r'Colour???phase plot of the Riemann $\zeta$???function', fontsize=14)
ax.legend(loc='upper right', framealpha=0.8, fontsize=10)

# 4.4 Optional colour???key inset (hue vs. brightness)
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

cax = inset_axes(ax, width="4%", height="30%", loc='lower left', borderpad=2)
grad_hue = np.linspace(0, 1, 256)[:, None]
grad_val = np.linspace(0, 1, 256)[None, :]
h = np.tile(grad_hue, (1, 256))
s_arr = np.ones_like(h)
v = np.tile(grad_val, (256, 1))
key_rgb = colors.hsv_to_rgb(np.stack([h, s_arr, v], axis=-1))
cax.imshow(key_rgb, aspect='auto', origin='lower')
cax.set_xticks([])
cax.set_yticks([0, 255])
cax.set_yticklabels([f'$10^{{{vmin:.0f}}}$', f'$10^{{{vmax:.0f}}}$'])
cax.set_ylabel('log$_{10}|\\zeta|$', fontsize=9)
cax.yaxis.tick_right()
cax.yaxis.set_label_position("right")

# 5.  Save and show
plt.tight_layout()
plt.savefig('riemann_zeta_phase_plot.png', dpi=300, bbox_inches='tight')
plt.show()
