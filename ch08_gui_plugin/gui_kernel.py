from abaqus import mdb

# Create I-Beam in model
def create_ibeam(flange_width, flange_thickness, 
  beam_height, web_thickness):

  # Create model
  ibeam_model_name = 'IBeamModel'
  if ibeam_model_name in mdb.models:
    del mdb.models[ibeam_model_name]
  ibeam_model = mdb.Model(name=ibeam_model_name)

  # Shorten dimension names
  fw_2 = flange_width/2.0
  tf = flange_thickness
  bh = beam_height
  wt_2 = web_thickness/2.0
  r = web_thickness

  # Create sketch
  s = ibeam_model.ConstrainedSketch(
    name='IBeamSketch', sheetSize=10.0)
  s.Line(point1=(fw_2, 0.0), point2=(-fw_2, 0.0))
  s.Line(point1=(-fw_2, 0.0), point2=(-fw_2, tf))
  s.Line(point1=(-fw_2, tf), point2=(-wt_2 - r, tf))
  s.ArcByCenterEnds(center=(-wt_2 - r, tf + r),
    point1=(-wt_2 - r, tf), point2=(-wt_2, tf + r),
    direction=COUNTERCLOCKWISE)
  s.Line(point1=(-wt_2, tf + r), point2=(-wt_2, bh - tf - r))
  s.ArcByCenterEnds(center=(-wt_2 - r, bh - tf - r),
    point1=(-wt_2, bh - tf - r), point2=(-wt_2 - r, bh - tf),
    direction=COUNTERCLOCKWISE)
  s.Line(point1=(-wt_2 - r, bh - tf), point2=(-fw_2, bh - tf))
  s.Line(point1=(-fw_2, bh - tf), point2=(-fw_2, bh))
  s.Line(point1=(-fw_2, bh), point2=(fw_2, bh))
  s.Line(point1=(fw_2, bh), point2=(fw_2, bh - tf))
  s.Line(point1=(fw_2, bh - tf), point2=(wt_2 + r, bh - tf))
  s.ArcByCenterEnds(center=(wt_2 + r, bh - tf - r),
    point1=(wt_2 + r, bh - tf), point2=(wt_2, bh - tf - r),
    direction=COUNTERCLOCKWISE)
  s.Line(point1=(wt_2, bh - tf - r), point2=(wt_2, tf + r))
  s.ArcByCenterEnds(center=(wt_2 + r, tf + r),
    point1=(wt_2, tf + r), point2=(wt_2 + r, tf),
    direction=COUNTERCLOCKWISE)
  s.Line(point1=(wt_2 + r, tf), point2=(fw_2, tf))
  s.Line(point1=(fw_2, tf), point2=(fw_2, 0.0))

  # Create part
  p = ibeam_model.Part(name='IBeamPart', 
    dimensionality=THREE_D, type=DEFORMABLE_BODY)
  p.BaseSolidExtrude(sketch=s, depth=0.5)
  del s  