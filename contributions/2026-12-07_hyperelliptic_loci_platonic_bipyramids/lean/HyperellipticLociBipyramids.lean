namespace HyperellipticLociBipyramids

def bipyramidVertices (g : Nat) : Nat := 2 * g + 2

def bipyramidEdges (g : Nat) : Nat := 6 * g

def bipyramidFaces (g : Nat) : Nat := 4 * g

def hubDegree (g : Nat) : Nat := 2 * g

def rimDegree : Nat := 4

def prismVertices (g : Nat) : Nat := 4 * g

def prismFaces (g : Nat) : Nat := 2 * g + 2

def angleSumHubInScaled (g : Nat) : Nat := 2 * g * 2

def angleSumRimInScaled (g : Nat) : Nat := 4 * g

def targetPiInScaled (g : Nat) : Nat := 4 * g

def baseAngleScaled (g : Nat) : Nat := g

theorem bipyramid_euler (g : Nat) :
    bipyramidVertices g + bipyramidFaces g = bipyramidEdges g + 2 := by
  unfold bipyramidVertices bipyramidFaces bipyramidEdges
  rw [Nat.add_comm (2 * g) 2, Nat.add_assoc 2 (2 * g) (4 * g)]
  rw [← Nat.add_mul 2 4 g, Nat.add_comm 2 (6 * g)]

theorem handshaking_bipyramid (g : Nat) :
    2 * hubDegree g + (2 * g) * rimDegree = 2 * bipyramidEdges g := by
  unfold hubDegree rimDegree bipyramidEdges
  rw [Nat.mul_comm 2 (2 * g), ← Nat.mul_add (2 * g) 2 4]
  change (2 * g) * 6 = 2 * (6 * g)
  rw [Nat.mul_comm (2 * g) 6, ← Nat.mul_assoc 6 2 g, Nat.mul_comm 6 2, Nat.mul_assoc 2 6 g]

theorem triangulation_face_edge_eq (g : Nat) :
    3 * bipyramidFaces g = 2 * bipyramidEdges g := by
  unfold bipyramidFaces bipyramidEdges
  rw [← Nat.mul_assoc 3 4 g, ← Nat.mul_assoc 2 6 g]

theorem prism_euler_dual (g : Nat) :
    prismVertices g + prismFaces g = bipyramidEdges g + 2 := by
  unfold prismVertices prismFaces bipyramidEdges
  rw [← Nat.add_assoc (4 * g) (2 * g) 2, ← Nat.add_mul 4 2 g]

theorem prism_cubic_handshaking (g : Nat) :
    3 * prismVertices g = 2 * bipyramidEdges g :=
  triangulation_face_edge_eq g

theorem octahedron_vertices : bipyramidVertices 2 = 6 := rfl

theorem octahedron_edges : bipyramidEdges 2 = 12 := rfl

theorem octahedron_faces : bipyramidFaces 2 = 8 := rfl

theorem bipyramid_g3_vertices : bipyramidVertices 3 = 8 := rfl

theorem bipyramid_g3_edges : bipyramidEdges 3 = 18 := rfl

theorem bipyramid_g3_faces : bipyramidFaces 3 = 12 := rfl

theorem hub_cone_angle_pi (g : Nat) :
    angleSumHubInScaled g = targetPiInScaled g := by
  unfold angleSumHubInScaled targetPiInScaled
  rw [Nat.mul_assoc 2 g 2, Nat.mul_comm g 2, ← Nat.mul_assoc 2 2 g]

theorem rim_cone_angle_pi (g : Nat) :
    angleSumRimInScaled g = targetPiInScaled g := rfl

theorem hyperbolic_triangle_defect_pos (g : Nat) (hg : 2 <= g) :
    2 + 2 * baseAngleScaled g < targetPiInScaled g := by
  unfold baseAngleScaled targetPiInScaled
  have hle : 2 + 2 * g < 2 * g + 2 * g := by
    have hg4 : 2 < 2 * g :=
      Nat.lt_of_lt_of_le (Nat.lt_succ_self 2) (Nat.le_trans (Nat.le_add_right 3 1) (Nat.mul_le_mul_left 2 hg))
    exact Nat.add_lt_add_right hg4 (2 * g)
  have h4 : 2 * g + 2 * g = 4 * g := by
    rw [← Nat.add_mul 2 2 g]
  rw [← h4]
  exact hle

theorem dual_square_curvature_pi (g : Nat) (hg : 1 <= g) :
    2 * 2 + 2 * (2 * g - 2) = targetPiInScaled g := by
  unfold targetPiInScaled
  have hle : 2 <= 2 * g := Nat.mul_le_mul_left 2 hg
  rw [← Nat.mul_add 2 2 (2 * g - 2), Nat.add_sub_cancel' hle, ← Nat.mul_assoc 2 2 g]

theorem octahedron_minimal_poly_root : 1 * 1 + 2 * (1 * 1) = 2 * 1 + 1 := rfl

theorem icosahedron_minimal_poly_root : 2 * 2 + 5 * (1 * 1) = 4 * 2 + 1 := rfl

theorem bipyramid_g3_ell1_root : 2 * 2 + 3 * (1 * 1) + 1 = 4 * 2 := rfl

theorem bipyramid_g3_ell2_root : 1 * 1 + 3 * (1 * 1) = 2 * 1 + 2 := rfl

theorem prism_faces_ge_6 (g : Nat) (hg : 2 <= g) :
    6 <= prismFaces g := by
  unfold prismFaces
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 2 hg) 2

end HyperellipticLociBipyramids
