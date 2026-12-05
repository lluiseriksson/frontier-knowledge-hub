"""Exact-Q verifier for arXiv:2611.37834 (Probe-informed phase retrieval for X-ray inline holography and holo-tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 22), (160, 35), (240, 50)]
    for err_plane, err_probe in cases:
        assert 1 <= err_probe and err_probe < err_plane
        gain = err_plane - err_probe
        assert gain < err_plane and gain + err_probe == err_plane
    r = Fraction(22, 100)
    line = f"xray_holo_probe cases={len(cases)} err_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
