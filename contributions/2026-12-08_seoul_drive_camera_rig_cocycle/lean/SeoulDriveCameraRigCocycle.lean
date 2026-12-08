/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11222
  Choi et al. — Seoul Drive Camera-Rig Cocycle Composition & Rig Invariance
  (20 theorems, Init-only).
-/

namespace SeoulDriveCameraRigCocycle

def worldLift (ps bs y : Int) : Int := y + ps - bs

def camDrop (pt bt x : Int) : Int := x + bt - pt

def rigTransfer (ps bs pt bt y : Int) : Int := camDrop pt bt (worldLift ps bs y)

theorem rigTransfer_static (p b y : Int) : rigTransfer p b p b y = y := by
  unfold rigTransfer camDrop worldLift
  rw [@Int.sub_eq_add_neg (y + p) b, @Int.sub_eq_add_neg ((y + p + -b) + b) p]
  rw [Int.add_assoc (y + p) (-b) b, Int.add_left_neg, Int.add_zero]
  rw [Int.add_assoc y p (-p), Int.add_right_neg, Int.add_zero]

theorem rigTransfer_same_ego (ps p b y : Int) : rigTransfer ps b p b y = y + ps - p := by
  unfold rigTransfer camDrop worldLift
  rw [@Int.sub_eq_add_neg (y + ps) b, Int.add_assoc (y + ps) (-b) b, Int.add_left_neg, Int.add_zero]

theorem rigTransfer_same_cam (p bs bt y : Int) : rigTransfer p bs p bt y = y + bt - bs := by
  unfold rigTransfer camDrop worldLift
  rw [@Int.sub_eq_add_neg (y + p) bs, Int.add_assoc y p (-bs), Int.add_comm p (-bs)]
  rw [<- Int.add_assoc y (-bs) p, Int.add_assoc (y + -bs) p bt, Int.add_comm p bt]
  rw [<- Int.add_assoc (y + -bs) bt p, Int.sub_eq_add_neg, Int.add_assoc ((y + -bs) + bt) p (-p)]
  rw [Int.add_right_neg, Int.add_zero, Int.add_assoc y (-bs) bt, Int.add_comm (-bs) bt]
  rw [<- Int.add_assoc y bt (-bs), <- @Int.sub_eq_add_neg (y + bt) bs]

theorem rigTransfer_shift_y (ps bs pt bt y c : Int) :
    rigTransfer ps bs pt bt (y + c) = rigTransfer ps bs pt bt y + c := by
  unfold rigTransfer camDrop worldLift
  rw [Int.add_assoc y c ps, Int.add_comm c ps, <- Int.add_assoc y ps c]
  rw [@Int.sub_eq_add_neg ((y + ps) + c) bs, Int.add_assoc (y + ps) c (-bs), Int.add_comm c (-bs)]
  rw [<- Int.add_assoc (y + ps) (-bs) c, <- @Int.sub_eq_add_neg (y + ps) bs]
  rw [Int.add_assoc ((y + ps - bs)) c bt, Int.add_comm c bt, <- Int.add_assoc (y + ps - bs) bt c]
  rw [@Int.sub_eq_add_neg ((y + ps - bs + bt) + c) pt, Int.add_assoc (y + ps - bs + bt) c (-pt)]
  rw [Int.add_comm c (-pt), <- Int.add_assoc (y + ps - bs + bt) (-pt) c]
  rw [<- @Int.sub_eq_add_neg (y + ps - bs + bt) pt]

theorem rigTransfer_roundtrip (ps bs pt bt y : Int) :
    rigTransfer pt bt ps bs (rigTransfer ps bs pt bt y) = y := by
  unfold rigTransfer camDrop worldLift
  -- telescope all 4 pairs cleanly
  rw [Int.sub_add_cancel (y + ps - bs + bt) pt, Int.add_sub_cancel, Int.sub_add_cancel (y + ps) bs, Int.add_sub_cancel]

theorem rigTransfer_inverse (ps bs y : Int) : camDrop ps bs (worldLift ps bs y) = y :=
  rigTransfer_static ps bs y

theorem worldLift_camDrop_roundtrip (p b x : Int) : worldLift p b (camDrop p b x) = x := by
  unfold worldLift camDrop
  rw [@Int.sub_eq_add_neg (x + b) p, Int.add_assoc (x + b) (-p) p, Int.add_left_neg, Int.add_zero, Int.add_sub_cancel]

theorem worldLift_mono_y {ps bs y1 y2 : Int} (h : y1 <= y2) :
    worldLift ps bs y1 <= worldLift ps bs y2 :=
  Int.sub_le_sub_right (Int.add_le_add_right h ps) bs

theorem camDrop_mono_x {pt bt x1 x2 : Int} (h : x1 <= x2) :
    camDrop pt bt x1 <= camDrop pt bt x2 :=
  Int.sub_le_sub_right (Int.add_le_add_right h bt) pt

theorem rigTransfer_mono_y {ps bs pt bt y1 y2 : Int} (h : y1 <= y2) :
    rigTransfer ps bs pt bt y1 <= rigTransfer ps bs pt bt y2 :=
  camDrop_mono_x (worldLift_mono_y h)

theorem rigTransfer_mono_ps {p1 p2 bs pt bt y : Int} (h : p1 <= p2) :
    rigTransfer p1 bs pt bt y <= rigTransfer p2 bs pt bt y :=
  camDrop_mono_x (Int.sub_le_sub_right (Int.add_le_add_left h y) bs)

theorem rigTransfer_anti_pt {ps bs p1 p2 bt y : Int} (h : p1 <= p2) :
    rigTransfer ps bs p2 bt y <= rigTransfer ps bs p1 bt y := by
  unfold rigTransfer camDrop
  exact Int.sub_le_sub_left h (worldLift ps bs y + bt)

theorem worldLift_zero_offset (b y : Int) : worldLift b b y = y := by
  unfold worldLift
  rw [Int.add_sub_cancel]

theorem camDrop_zero_offset (b x : Int) : camDrop b b x = x := by
  unfold camDrop
  rw [Int.add_sub_cancel]

theorem worldLift_shift_y (ps bs y c : Int) : worldLift ps bs (y + c) = worldLift ps bs y + c := by
  unfold worldLift
  rw [Int.add_assoc y c ps, Int.add_comm c ps, <- Int.add_assoc y ps c]
  rw [@Int.sub_eq_add_neg (y + ps + c) bs, Int.add_assoc (y + ps) c (-bs), Int.add_comm c (-bs)]
  rw [<- Int.add_assoc (y + ps) (-bs) c, <- @Int.sub_eq_add_neg (y + ps) bs]

theorem rigTransfer_gauge_shift (ps bs pt bt y c : Int) :
    rigTransfer (ps + c) bs (pt + c) bt y = rigTransfer ps bs pt bt y := by
  unfold rigTransfer camDrop worldLift
  rw [<- Int.add_assoc y ps c, @Int.sub_eq_add_neg (y + ps + c) bs, Int.add_assoc (y + ps) c (-bs), Int.add_comm c (-bs)]
  rw [<- Int.add_assoc (y + ps) (-bs) c, Int.add_assoc ((y + ps + -bs)) c bt, Int.add_comm c bt]
  rw [<- Int.add_assoc (y + ps + -bs) bt c, @Int.sub_eq_add_neg (y + ps + -bs + bt + c) (pt + c)]
  rw [@Int.neg_add pt c, Int.add_assoc (y + ps + -bs + bt) c (-pt + -c)]
  rw [Int.add_comm (-pt) (-c), <- Int.add_assoc c (-c) (-pt), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (y + ps + -bs + bt) pt, <- @Int.sub_eq_add_neg (y + ps) bs]

theorem worldLift_sample : worldLift 10 3 7 = 14 := rfl

theorem camDrop_sample : camDrop 12 4 14 = 6 := rfl

theorem rigTransfer_static_sample : rigTransfer 10 3 10 3 7 = 7 := rfl

theorem rigTransfer_sample : rigTransfer 10 3 12 4 7 = 6 := rfl

end SeoulDriveCameraRigCocycle
