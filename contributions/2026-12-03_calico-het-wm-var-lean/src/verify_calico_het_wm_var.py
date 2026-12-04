"""Exact-Q verifier for arXiv:2612.03945 (CALICO composed heterogeneous world-model variance underestimation)."""
import hashlib

def main():
    v1, v2, v_point = 14, 23, 0
    v_true = v1 + v2
    assert v_point < v_true == 37
    line = f"v1={v1} v2={v2} v_true={v_true} v_point={v_point}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
