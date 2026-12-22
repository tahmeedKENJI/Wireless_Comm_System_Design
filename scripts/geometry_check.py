"""Reproduce the geometry, separability and link-budget numbers in docs/01_problem_setup.md."""

import numpy as np

# Scenario (metres): 2D vertical slice, x = ground distance, y = height
BS = np.array([0.0, 75.0])
NODES = {
    "U1": (50.0, 0.0),
    "U2": (100.0, 0.0),
    "U3": (150.0, 0.0),
    "U4": (200.0, 0.0),
    "T": (100.0, 50.0),
}

C = 3e8            # speed of light (m/s)
FC = 30e9          # carrier frequency (Hz)
LAM = C / FC       # wavelength (m)
N = 10             # elements per array
D_SPACING = LAM / 2
B = 100e6          # bandwidth (Hz)
NF_DB = 7.0        # noise figure (dB)
PT_DBM = 30.0      # total transmit power (dBm)
ARRAY_GAIN_DB = 10 * np.log10(N)


def steering(sin_theta):
    """ULA steering vector for spatial frequency sin(theta)."""
    n = np.arange(N)
    return np.exp(1j * 2 * np.pi * D_SPACING / LAM * n * sin_theta)


def angles(tilt_deg):
    """Distance, angle below horizontal, angle from broadside, sin(angle)."""
    out = {}
    for k, p in NODES.items():
        v = np.array(p) - BS
        r = np.linalg.norm(v)
        direction = np.degrees(np.arctan2(v[1], v[0]))   # negative = below horizontal
        theta = direction + tilt_deg                     # from broadside
        out[k] = (r, -direction, theta, np.sin(np.radians(theta)))
    return out


def correlation(sins):
    keys = list(sins)
    return keys, np.array(
        [[abs(np.vdot(steering(sins[i]), steering(sins[j]))) / N for j in keys] for i in keys]
    )


def main():
    for tilt in (0.0, 35.0):
        print(f"\n=== Broadside tilted {tilt:.0f} deg below horizontal ===")
        ang = angles(tilt)
        print(f"{'node':5}{'r (m)':>9}{'below hor.':>12}{'theta':>9}{'sin':>8}")
        for k, (r, below, theta, s) in ang.items():
            print(f"{k:5}{r:9.1f}{below:11.1f}°{theta:8.1f}°{s:8.3f}")
        keys, rho = correlation({k: v[3] for k, v in ang.items()})
        print("LoS correlation rho =", keys)
        print(np.round(rho, 2))

    noise_dbm = -174 + 10 * np.log10(B) + NF_DB
    print(f"\nNoise power: {noise_dbm:.1f} dBm")

    for k in ("U1", "U4"):
        r = np.linalg.norm(np.array(NODES[k]) - BS)
        fspl = 20 * np.log10(4 * np.pi * r / LAM)
        print(f"{k}: FSPL {fspl:.1f} dB, SNR {PT_DBM - fspl + ARRAY_GAIN_DB - noise_dbm:.1f} dB")

    r_t = np.linalg.norm(np.array(NODES["T"]) - BS)
    pt_w = 10 ** ((PT_DBM - 30) / 10)
    for rcs in (1.0, 0.1, 0.01):
        pr_dbm = 10 * np.log10(pt_w * LAM**2 * rcs / ((4 * np.pi) ** 3 * r_t**4)) + 30
        snr = pr_dbm + 2 * ARRAY_GAIN_DB - noise_dbm
        print(
            f"RCS {rcs:5} m^2: radar SNR per snapshot {snr:6.1f} dB, "
            f"L=256 {snr + 10*np.log10(256):6.1f} dB, L=4096 {snr + 10*np.log10(4096):6.1f} dB"
        )

    aperture = (N - 1) * D_SPACING
    print(f"\nRayleigh distance: {2 * aperture**2 / LAM:.3f} m")
    print(f"Aperture delay: {aperture / C * 1e9:.2f} ns (sample time {1e9 / B:.0f} ns)")


if __name__ == "__main__":
    main()
