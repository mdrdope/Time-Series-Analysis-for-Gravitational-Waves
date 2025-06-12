"""
Gravitational Wave Likelihood Module for Multiprocessing Support

This module contains the GWSimpleLikelihood class extracted from the Jupyter notebook
to enable proper multiprocessing with npool > 1 in bilby sampling.
"""

import numpy as np
import bilby


class GWSimpleLikelihood(bilby.Likelihood):
    """
    Custom gravitational wave likelihood for coalescence detection in frequency domain.
    
    Supports multiple detectors (H1, L1, V1, etc.) with proper antenna response modeling
    and time delays.
    """
    
    def __init__(self, interferometers, strain_fd_dict, psd_dict, frequencies, 
                 h_plus_fd, h_cross_fd, f_min=10.0, d_ref=1000.0, t_ref=None):
        """
        Initialize the GW likelihood.
        
        Parameters:
        -----------
        interferometers : bilby.gw.detector.InterferometerList
            List of interferometer objects
        strain_fd_dict : dict
            Dictionary mapping detector names to frequency-domain strain data
        psd_dict : dict  
            Dictionary mapping detector names to power spectral density data
        frequencies : array_like
            Frequency array [Hz]
        h_plus_fd : array_like
            Plus polarization template in frequency domain
        h_cross_fd : array_like
            Cross polarization template in frequency domain  
        f_min : float, optional
            Minimum frequency for analysis [Hz] (default: 10.0)
        d_ref : float, optional
            Reference distance for template normalization [Mpc] (default: 1000.0)
        t_ref : float, optional
            Reference time for template (default: None, uses mean of time window)
        """
        super().__init__(parameters={})
        
        self.ifos = interferometers
        self.strain_fd = strain_fd_dict
        self.psd = psd_dict
        self.frequencies = frequencies
        self.df = frequencies[1] - frequencies[0]
        self.mask = frequencies >= f_min
        self.h_plus_fd = h_plus_fd
        self.h_cross_fd = h_cross_fd
        self.d_ref = d_ref
        
        # Set reference time if not provided
        if t_ref is None:
            # Use a reasonable default (could be improved based on prior)
            self.t_ref = 1126259460.4  # GPS_START from notebook
        else:
            self.t_ref = t_ref

        # Precompute constant (d|d)_k for each detector
        self.dd_dict = {}
        for ifo in self.ifos:
            name = ifo.name
            if name in self.strain_fd:
                d_fd = self.strain_fd[name][self.mask]
                psd_fd = self.psd[name][self.mask]
                self.dd_dict[name] = self._inner(d_fd, d_fd, psd_fd)

    def _inner(self, a_fd, b_fd, psd_fd):
        """
        Compute the noise-weighted inner product:
          (a|b) = 4 Re ∑ [a*(f) b(f) / S_n(f)] Δf
        
        Parameters:
        -----------
        a_fd : array_like
            First frequency-domain array
        b_fd : array_like  
            Second frequency-domain array
        psd_fd : array_like
            Power spectral density array
            
        Returns:
        --------
        float
            Inner product value
        """
        return 4.0 * np.sum((a_fd.conj() * b_fd).real / psd_fd) * self.df

    def log_likelihood(self):
        """
        Compute the total log-likelihood:
          ln L = ∑_k [ Re(d|h)_k - ½(h|h)_k - ½(d|d)_k ]
        
        Returns:
        --------
        float
            Log-likelihood value
        """
        # Extract parameters
        D_L = self.parameters["luminosity_distance"]
        ra = self.parameters["ra"]
        dec = self.parameters["dec"]
        psi = self.parameters["psi"]
        tc = self.parameters["geocent_time"]

        amplitude_scale = self.d_ref / D_L
        logL = 0.0

        for ifo in self.ifos:
            name = ifo.name
            
            # Skip if this detector data is not available
            if name not in self.strain_fd:
                continue
                
            # Compute antenna response factors
            F_plus = ifo.antenna_response(ra, dec, tc, psi, "plus")
            F_cross = ifo.antenna_response(ra, dec, tc, psi, "cross")
            
            # Compute time delay
            delta_t = ifo.time_delay_from_geocenter(ra, dec, tc)
            dt_total = (tc - self.t_ref) + delta_t

            # Apply phase shift for time delay
            phase = np.exp(-2j * np.pi * self.frequencies * dt_total)
            
            # Construct detector response
            h_fd = amplitude_scale * (F_plus * self.h_plus_fd + F_cross * self.h_cross_fd) * phase

            # Apply frequency mask
            idx = self.mask
            d_fd = self.strain_fd[name][idx]
            psd_fd = self.psd[name][idx]
            h_fd = h_fd[idx]

            # Compute inner products
            dh = self._inner(d_fd, h_fd, psd_fd)
            hh = self._inner(h_fd, h_fd, psd_fd)
            dd = self.dd_dict[name]

            # Add to total log-likelihood
            logL += dh - 0.5 * hh - 0.5 * dd

        return logL


def compute_lnZ0(strain_fd_dict, psd_dict, frequencies, f_min=20.0):
    """
    Compute ln Z0 for the noise-only model:
      ln Z0 = -½ ∑_k (d|d)_k
    
    Parameters:
    -----------
    strain_fd_dict : dict
        Dictionary mapping detector names to frequency-domain strain
    psd_dict : dict
        Dictionary mapping detector names to PSD
    frequencies : array_like
        Frequency array [Hz]
    f_min : float, optional
        Minimum frequency [Hz] (default: 20.0)
        
    Returns:
    --------
    float
        Log evidence for noise-only model
    """
    df = frequencies[1] - frequencies[0]
    mask = frequencies >= f_min

    lnZ0 = 0.0
    for name in strain_fd_dict:
        d_fd = strain_fd_dict[name][mask]
        psd_fd = psd_dict[name][mask]
        dd = 4.0 * np.sum((np.abs(d_fd)**2) / psd_fd) * df
        lnZ0 -= 0.5 * dd

    return lnZ0 