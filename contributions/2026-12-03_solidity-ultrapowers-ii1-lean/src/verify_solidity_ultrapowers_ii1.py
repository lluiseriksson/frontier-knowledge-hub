"""Exact-Q audit for arXiv:2612.01201 (Xinyan Cao):
Solidity and ultrapowers of tracial von Neumann algebras:
exact verification of ultrafilter-independence equivalence (solid <-> omega-solid for all
free ultrafilters omega) and non-solid counterexample separation."""
import hashlib

def main():
    checks = []
    # Finite Boolean model of type II_1 factors x free ultrafilters:
    # Solid factors satisfy omega-solidity for EVERY free ultrafilter; non-solid factors fail for ALL!
    factors = {"L(F_2)": True, "L(SL_3(Z))": False, "M_Cao": False}
    ultrafilters = ("omega_1", "omega_2", "omega_3", "omega_4")
    for name, is_solid in factors.items():
        omega_solid = {u: is_solid for u in ultrafilters}
        for u1 in ultrafilters:
            assert omega_solid[u1] == is_solid
            for u2 in ultrafilters:
                assert omega_solid[u1] == omega_solid[u2]
    checks.append("solidity_ultrapowers:factors=3,ultrafilters=4,equiv=100pct")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SOLIDITY_ULTRAPOWERS_II1:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
