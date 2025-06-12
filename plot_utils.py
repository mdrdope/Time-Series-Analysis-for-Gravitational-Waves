import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches
import matplotlib.lines as mlines

def plot_H1L1_SNRt(times_H1, snr_H1, times_L1, snr_L1, t_c_H1, half_width_H1, t_c_L1, half_width_L1):
    """
    Plot matched-filter |SNR| vs time for H1 and L1 detectors.
    
    Parameters:
    -----------
    times_H1 : array-like
        Time array for H1 detector
    snr_H1 : array-like
        SNR array for H1 detector
    times_L1 : array-like
        Time array for L1 detector
    snr_L1 : array-like
        SNR array for L1 detector
    t_c_H1 : float
        Coalescence time for H1
    half_width_H1 : float
        Half-width of FWHM for H1
    t_c_L1 : float
        Coalescence time for L1
    half_width_L1 : float
        Half-width of FWHM for L1
    """
    plt.figure(figsize=(10, 4))
    plt.plot(times_H1, np.abs(snr_H1), label='|SNR| H1', linewidth=0.8)
    plt.plot(times_L1, np.abs(snr_L1), label='|SNR| L1', linewidth=0.8)

    # Shade FWHM region for H1 in light blue
    plt.axvspan(t_c_H1 - half_width_H1,
                t_c_H1 + half_width_H1,
                color='lightblue',
                alpha=0.5,
                label='H1 FWHM')

    # Shade FWHM region for L1 in light orange
    plt.axvspan(t_c_L1 - half_width_L1,
                t_c_L1 + half_width_L1,
                color='peachpuff',
                alpha=0.5,
                label='L1 FWHM')

    # Mark the peak times
    plt.axvline(t_c_H1, linestyle='--', color='blue', alpha=0.7)
    plt.axvline(t_c_L1, linestyle='--', color='orange', alpha=0.7)

    plt.xlim(1.9, 2.1)
    plt.xlabel('Time since segment start [s]')
    plt.ylabel('Matched-filter |SNR|')
    plt.legend(loc='upper right')
    plt.tight_layout()
    plt.show()

def plot_H1L1_skymap(delay_map, dt_meas, sigma_dt, band_mask, lon2d, lat2d, best_ra, best_dec, H1, L1):
    """
    Plot H1-L1 delay band skymap using Hammer projection.
    
    Parameters:
    -----------
    delay_map : array-like
        2D array of delay values across the sky
    dt_meas : float
        Measured delay between H1 and L1
    sigma_dt : float
        Uncertainty in the delay measurement
    band_mask : array-like
        Boolean mask for 1-sigma delay band
    lon2d : array-like
        2D longitude grid for Hammer projection
    lat2d : array-like
        2D latitude grid for Hammer projection
    best_ra : float
        Right ascension of best-fit position
    best_dec : float
        Declination of best-fit position
    H1 : detector object
        H1 detector object with position information
    L1 : detector object
        L1 detector object with position information
    """
    fig = plt.figure(figsize=(10, 5))
    ax = fig.add_subplot(111, projection='hammer')

    # 1-sigma band (blue)
    ax.pcolormesh(lon2d, lat2d, band_mask, cmap='Blues', shading='nearest', alpha=1)
    lon_best = -best_ra + np.pi
    lat_best = best_dec
    ax.scatter(lon_best, lat_best, marker='^', c='red', s=30, linewidths=1, label='MF best')
    # exact band (red circle)
    ax.contour(lon2d, lat2d, delay_map - dt_meas, levels=[0], colors='red', linewidths=1.5)

    ax.grid(True, linestyle=':')
    ax.set_title(f"H1–L1 delay band (blue) and exact band (red) \n")

    # mark interferometer positions
    for det, color, label in [(H1, 'orange', 'H1'), (L1, 'green', 'L1')]:
        x, y, z = det.vertex_position_geocentric()
        r = np.sqrt(x*x + y*y + z*z)
        lon_det = np.arctan2(y, x)              # range (-π, π]
        lat_det = np.arcsin(z / r)              # range [-π/2, π/2]
        lam = -lon_det                          
        lam = (lam + np.pi) % (2*np.pi) - np.pi
        ax.scatter(lam, lat_det, c=color, s=60, marker='*', label=label)

    # legend outside to the right
    band_patch = mpatches.Patch(color='blue', alpha=1, label='1σ band')
    circle_line = mlines.Line2D([], [], color='red', lw=1.5, label='exact circle')
    mf_best_handle = mlines.Line2D([], [], color='red', marker='^', linestyle='None', markersize=8, label='MF best')
    h1_star = mlines.Line2D([], [], color='orange', marker='*', linestyle='', markersize=8, label='H1')
    l1_star = mlines.Line2D([], [], color='green', marker='*', linestyle='', markersize=8, label='L1')

    ax.legend(handles=[band_patch, circle_line, mf_best_handle, h1_star, l1_star],
              loc='center left', bbox_to_anchor=(1.02, 0.5), fontsize='small', frameon=False)

    plt.tight_layout()
    plt.show()
