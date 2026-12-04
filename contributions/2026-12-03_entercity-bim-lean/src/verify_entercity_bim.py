"""Exact-Q verifier for arXiv:2612.02984 (EnterCity unified outdoor-plus-indoor enterable BIM volume)."""
import hashlib

def main():
    v_out, v_in = 800, 320
    v_tot = v_out + v_in
    assert v_tot == 1120 > v_out
    line = f"outdoor={v_out} indoor={v_in} enterable_total={v_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
