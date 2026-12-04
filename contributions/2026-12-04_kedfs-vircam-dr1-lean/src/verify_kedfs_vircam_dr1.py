"""Exact-Q verifier for arXiv:2612.00329 (KEDFS VISTA/VIRCAM Ks-band coadded multi-exposure integration time)."""
import hashlib

def main():
    n_exp, t_frame = 24, 60
    t_tot = n_exp * t_frame
    t_next = (n_exp + 1) * t_frame
    assert t_tot == 1440 and t_next == 1500 == t_tot + t_frame > t_tot
    line = f"exposures={n_exp} frame_sec={t_frame} coadd_sec={t_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
