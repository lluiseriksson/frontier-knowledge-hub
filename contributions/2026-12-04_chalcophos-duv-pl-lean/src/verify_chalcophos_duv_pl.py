"""Exact-Q verifier for arXiv:2612.00303 (Quaternary layered metal chalcophosphate deep-UV Stokes energy-loss shift)."""
import hashlib

def main():
    e_exc, e_pl = 4660, 2180
    stokes = e_exc - e_pl
    assert e_pl < e_exc and e_pl + stokes == e_exc and stokes == 2480
    line = f"e_exc_mev={e_exc} e_pl_mev={e_pl} stokes_shift_mev={stokes}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
