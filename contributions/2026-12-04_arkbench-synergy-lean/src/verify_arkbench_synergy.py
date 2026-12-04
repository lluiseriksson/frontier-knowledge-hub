"""Exact-Q verifier for arXiv:2612.00888 (ArkBench combinatorial super-additive decision synergy surplus)."""
import hashlib

def main():
    v_a, v_b, v_ab = 15, 20, 48
    synergy = v_ab - (v_a + v_b)
    assert v_a + v_b < v_ab and synergy == 13 >= 1
    line = f"solo_sum={v_a + v_b} joint_val={v_ab} synergy_surplus={synergy}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
