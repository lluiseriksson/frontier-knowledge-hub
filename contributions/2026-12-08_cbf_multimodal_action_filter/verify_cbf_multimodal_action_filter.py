"""Zero-float exact-Q verifier for arXiv:2612.11472 (CBF Multimodal Action Filter)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # Discrete-time CBF invariance h(x') >= (1 - alpha)*h(x) >= 0 under psi(x, a) >= 0
    for alpha in (Fraction(1, 5), Fraction(1, 2), Fraction(1, 1)):
        hx = [Fraction(2, 1), Fraction(3, 2), Fraction(4, 5)]
        # Candidate actions produce next barrier values hx_next
        actions = {
            "a1_safe": [Fraction(9, 5), Fraction(7, 5), Fraction(3, 4)],
            "a2_unsafe": [Fraction(1, 10), Fraction(1, 2), Fraction(-1, 5)],
        }
        psis = {}
        for name, hx_p in actions.items():
            margins = [(hp - h) + alpha * h for h, hp in zip(hx, hx_p)]
            psi = min(margins)
            psis[name] = psi
            if psi >= 0:
                for h, hp in zip(hx, hx_p):
                    assert hp >= (1 - alpha) * h >= 0
        assert psis["a1_safe"] >= 0 > psis["a2_unsafe"]
        records.append({"alpha": str(alpha), "psi_safe": str(psis["a1_safe"]), "psi_unsafe": str(psis["a2_unsafe"])})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
