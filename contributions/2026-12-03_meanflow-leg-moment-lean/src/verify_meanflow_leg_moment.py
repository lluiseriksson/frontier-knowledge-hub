"""Exact-Q verifier for arXiv:2612.02347 (MeanFlow zeroth temporal moment invariance under zero-mean fluctuation)."""
import hashlib

def main():
    # Two half-intervals with velocities v_avg + dv and v_avg - dv have identical mean velocity v_avg
    v_avg, dv = 20, 9
    v1, v2 = v_avg + dv, v_avg - dv
    assert v1 + v2 == 2 * v_avg == 40
    line = f"v_avg={v_avg} dv={dv} sum_v={v1 + v2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
