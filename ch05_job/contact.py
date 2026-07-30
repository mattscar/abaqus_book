from abaqus import *
from abaqusConstants import *

# Access model
model = mdb.models['Model-1']

# Create block sketch
sheet_size = 200.0
block_dim = 20.0
block_sketch = model.ConstrainedSketch(name='BlockSketch', sheetSize=sheet_size)
block_sketch.rectangle(point1=(0.0, 0.0), point2=(block_dim, block_dim))

# Extrude block
block_part = model.Part(name='Block', dimensionality=THREE_D, 
  type=DEFORMABLE_BODY)
block_part.BaseSolidExtrude(sketch=block_sketch, depth=block_dim)

# Create plate sketch
plate_dim = 100.0
plate_height = 5.0
plate_sketch = model.ConstrainedSketch(name='PlateSketch', sheetSize=sheet_size)
plate_sketch.rectangle(point1=(0.0, 0.0), point2=(plate_dim, plate_dim))

# Extrude plate
plate_part = model.Part(name='Plate', dimensionality=THREE_D, 
  type=DEFORMABLE_BODY)
plate_part.BaseSolidExtrude(sketch=plate_sketch, depth=plate_height)

# Add instances to assembly
assembly = model.rootAssembly
block_instance = assembly.Instance(
  name='BlockInstance', part=block_part, dependent=ON)
plate_instance = assembly.Instance(
  name='PlateInstance', part=plate_part, dependent=ON)

# Access the block geometry
block_top_face = block_instance.faces.findAt(((plate_dim/2 + block_dim/2, plate_dim/2 + block_dim/2, plate_height + block_dim), ))
block_top_region = assembly.Set(name='BlockTopSet', faces=block_top_face)
block_bot_face = block_instance.faces.findAt(((plate_dim/2 + block_dim/2, plate_dim/2 + block_dim/2, plate_height), ))
block_surf = assembly.Surface(name='BlockBotSurf', side1Faces=block_bot_face)

# Access the plate geometry
plate_top_face = plate_instance.faces.findAt(((plate_dim/2, plate_dim/2, plate_height), ))
plate_surf = assembly.Surface(name='PlateTopSurf', side1Faces=plate_top_face)
plate_bot_face = plate_instance.faces.findAt(((plate_dim/2, plate_dim/2, 0.0), ))
plate_bot_region = assembly.Set(name='PlateBottomSet', faces=plate_bot_face)

# Position the block on the plate
assembly.translate(instanceList=('BlockInstance',), 
  vector=(plate_dim/2, plate_dim/2, plate_height))
  
# Create the simulation step
model.StaticStep(name='SlidingStep', previous='Initial', nlgeom=ON)

# Set boundary conditions
model.EncastreBC(name='FixPlate', 
  createStepName='Initial', region=plate_bot_region)
model.DisplacementBC(name='SlideBlock', 
  createStepName='SlidingStep', region=block_top_region, u1=20.0, u2=-0.1)

# Define the contact property
friction = model.ContactProperty('Friction')
friction.TangentialBehavior(formulation=PENALTY, fraction=0.1, table=((0.15, ),))
friction.NormalBehavior(allowSeparation=ON, pressureOverclosure=HARD)

# Create the interaction
model.SurfaceToSurfaceContactStd(name='Contact', createStepName='Initial', 
  main=plate_surf, secondary=block_surf, sliding=FINITE, 
  interactionProperty='Friction')