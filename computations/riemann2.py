#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Extended colour???phase plot of the Riemann ?????function
-------------------------------------------------
Plot an arbitrary number of non???trivial zeros, automatically
adjusting the vertical range and resolution.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colors
from scipy import special
import mpmath as mp

# ----------------------------------------------------------------------
# 1.  USER PARAMETERS
# ----------------------------------------------------------------------
N_zeros = 200            # how many zeros you want to display
vmin, vmax = -5.0, 2.0   # magnitude (log10) scaling ??? keep the same as before
sigma_min, sigma_max = -2.0, 2.0   # horizontal window (unchanged)

# ----------------------------------------------------------------------
# 2.  Generate the first N_zeros zeros (imaginary parts ??_n)
# ----------------------------------------------------------------------
try:
    zeros = np.array([special.zetazero(k) for k in range(1, N_zeros + 1)], dtype=float)
except AttributeError:
    mp.mp.dps = 30
    zeros = np.array([float(mp.zetazero(k).imag) for k in range(1, N_zeros + 1)])

??_max = zeros.max()
t_margin = 0.10 * ??_max                # 10???% extra space on top/bottom
t_min, t_max = -??_max - t_margin, ??_max + t_margin

# ----------------------------------------------------------------------
# 3.  Grid definition (now scaled to the new vertical window)
# ----------------------------------------------------------------------
pixels_per_t = 2000 / 60.0               # ???33.3 pixels per unit of t (original: 2000 over 60)
N_t = int(np.ceil(pixels_per_t * (t_max - t_min)))   # vertical resolution

N_sigma = 800                           # keep original horizontal resolution
sigma = np.linspace(sigma_min, sigma_max, N_sigma)
t = np.linspace(t_min, t_max, N_t)

Sigma, T = np.meshgrid(sigma, t)        # (N_t, N_sigma)
s = Sigma + 1j * T

# ----------------------------------------------------------------------
# 4.  Evaluate ??(s) (SciPy, double precision)
# ----------------------------------------------------------------------
zeta_vec = np.vectorize(lambda z: special.zeta(z, 1))
z = zeta_vec(s)

# ----------------------------------------------------------------------
# 5.  HSV conversion
# ----------------------------------------------------------------------
arg = np.angle(z)                       # (?????, ??]
hue = (arg + np.pi) / (2.0 * np.pi)        # 0 ??? 1

mag = np.abs(z)
mag_floor = 1e-12
mag_clipped = np.where(mag < mag_floor, mag_floor, mag)
logmag = np.log10(mag_clipped)

value = np.clip((logmag - vmin) / (vmax - vmin), 0.0, 1.0)

# Ensure hue is finite at the forced zeros
hue = np.where(mag < mag_floor, 0.0, hue)
hue = np.nan_to_num(hue, nan=0.0)

saturation = np.ones_like(hue)
hsv = np.stack([hue, saturation, value], axis=-1)
rgb = colors.hsv_to_rgb(hsv)

# ----------------------------------------------------------------------
# 6.  Plot
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 7), dpi=150)

ax.imshow(
    rgb,
    origin='lower',
    extent=[sigma_min, sigma_max, t_min, t_max],
    interpolation='bilinear'
)

# Critical line (fixed LaTeX fraction)
ax.axvline(0.5, color='white', ls='--', lw=1.5,
           label=r'Critical line $\sigma=\frac{1}{2}$')

# Plot the zeros (both +?? and ?????)
zero_sigma = np.full_like(zeros, 0.5)
ax.plot(zero_sigma, zeros, 'o', markersize=4, color='red',
        label=f'First {N_zeros} non???trivial zeros')
ax.plot(zero_sigma, -zeros, 'o', markersize=4, color='red')

# Labels, title, legend
ax.set_xlabel(r'Re$(s)=\sigma$', fontsize=12)
ax.set_ylabel(r'Im$(s)=t$', fontsize=12)
ax.set_title(r'Colour???phase plot of the Riemann $\zeta$???function', fontsize=14)
ax.legend(loc='upper right', framealpha=0.8, fontsize=10)

# ----------------------------------------------------------------------
# 7.  Log???scale colour bar (right side)
# ----------------------------------------------------------------------
cmap = colors.ListedColormap(
    [colors.hsv_to_rgb([h, 1.0, v])
     for h, v in zip(np.linspace(0, 1, 256), np.linspace(0, 1, 256))]
)
norm = colors.Normalize(vmin=vmin, vmax=vmax)

sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
sm.set_array([])
cbar = plt.colorbar(sm, ax=ax, fraction=0.045, pad=0.04)
cbar.set_label(r'$\log_{10}\!|\,\zeta(\sigma+i t)\,|$', fontsize=11)
cbar.set_ticks(np.arange(vmin, vmax + 1, 1))
cbar.set_ticklabels([rf'$10^{{{int(k)}}}$' for k in np.arange(vmin, vmax + 1, 1)])

# ----------------------------------------------------------------------
# 8.  Save / show
# ----------------------------------------------------------------------
plt.tight_layout()
plt.savefig('riemann_zeta_many_zeros.png', dpi=300, bbox_inches='tight')
plt.show()
