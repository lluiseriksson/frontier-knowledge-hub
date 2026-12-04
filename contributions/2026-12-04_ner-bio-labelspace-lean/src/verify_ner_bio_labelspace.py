"""Exact-Q verifier for arXiv:2612.02263 (NER BIO (2C+1) vs BIOES (4C+1) label-space cardinality hierarchy)."""
import hashlib

def main():
    C = 8
    bio = 2 * C + 1
    bioes = 4 * C + 1
    assert C < bio < bioes and bio == 17 and bioes == 33 and bioes - bio == 2 * C
    line = f"entity_types={C} bio_tags={bio} bioes_tags={bioes}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
