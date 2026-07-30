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

# Create the material
material = model.Material(name='Steel')
material.Density(table=((7850.0, ), ))
material.Elastic(table=((200e9, 0.3), )) 

# Create a section
model.HomogeneousSolidSection(name='SteelSection', material='Steel')

# Assign the section to the block
block_region = block_part.Set(cells=block_part.cells, name='BlockAll')
block_part.SectionAssignment(region=block_region, sectionName='SteelSection')

# Assign the section to the plate
plate_region = plate_part.Set(cells=plate_part.cells, name='PlateAll')
plate_part.SectionAssignment(region=plate_region, sectionName='SteelSection')

# Add instances to assembly
assembly = model.rootAssembly
block_instance = assembly.Instance(
  name='BlockInstance', part=block_part, dependent=ON)
plate_instance = assembly.Instance(
  name='PlateInstance', part=plate_part, dependent=ON)

# Position the block on the plate
assembly.translate(instanceList=('BlockInstance',), 
  vector=(plate_dim/2, plate_dim/2, plate_height))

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
block_entire_region = assembly.Set(name='BlockEntireSet', cells=block_instance.cells)
  
# Step 1: Establish Contact
model.StaticStep(name='EstablishContact', previous='Initial', 
  nlgeom=ON, initialInc=0.1, minInc=1e-5, maxInc=1.0)

# Step 2: Slide
model.StaticStep(name='SlidingStep', previous='EstablishContact', 
  nlgeom=ON, initialInc=0.05, minInc=1e-8, maxInc=0.1)

# Fix plate position
model.EncastreBC(name='FixPlate', createStepName='Initial', 
  region=plate_bot_region)

# Apply gravity load
model.Gravity(name='Gravity', createStepName='EstablishContact', 
  comp3=-9.81, distributionType=UNIFORM, field='')

# Hold block in place
model.DisplacementBC(name='BlockMotion', createStepName='EstablishContact', 
  region=block_entire_region, u1=0.0, u2=0.0)

# Push block along plate
model.boundaryConditions['BlockMotion'].setValuesInStep(
  stepName='SlidingStep', u1=20.0)

# Define the contact property
friction = model.ContactProperty('Friction')
friction.TangentialBehavior(formulation=PENALTY, fraction=0.1, table=((0.15, ),))
friction.NormalBehavior(allowSeparation=ON, pressureOverclosure=HARD)

# Create the interaction
model.SurfaceToSurfaceContactStd(name='Contact', createStepName='Initial', 
  main=plate_surf, secondary=block_surf, sliding=FINITE, 
  interactionProperty='Friction')
  
# Delete default output requests
del model.fieldOutputRequests['F-Output-1']
del model.historyOutputRequests['H-Output-1']  

# Create a history output request
model.HistoryOutputRequest(name='Model_Energy', 
  createStepName='SlidingStep', variables=('ALLSE', ))