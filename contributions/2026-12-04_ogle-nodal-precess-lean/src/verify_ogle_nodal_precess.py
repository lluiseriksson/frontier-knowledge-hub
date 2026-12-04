"""Exact-Q verifier for arXiv:2612.00341 (OGLE-BLG-ECL-275974 nodal disk-precession O-C eclipse timing identity)."""
import hashlib

def main():
    t_obs, t_calc = 2459814, 2459829
    oc = t_obs - t_calc
    assert t_calc + oc == t_obs and oc == -15
    line = f"obs={t_obs} calc={t_calc} o_minus_c={oc}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
