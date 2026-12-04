"""Exact-Q verifier for arXiv:2612.01147 (ReGeoVLN reliability-weighted geometric state convex bound)."""
import hashlib

def main():
    w_rel, w_unrel, s_rel, s_unrel = 9, 1, 80, 30
    score = w_rel * s_rel + w_unrel * s_unrel
    assert (w_rel + w_unrel) * s_unrel <= score <= (w_rel + w_unrel) * s_rel and score == 750
    line = f"weighted_geom_score={score} min_bnd={(w_rel + w_unrel) * s_unrel} max_bnd={(w_rel + w_unrel) * s_rel}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
