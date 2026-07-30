from abaqus import *
from abaqusConstants import *

# Access model
model = mdb.models['Model-1']

# Create sketch for handle
handle_radius = 5.0
handle_height = 100.0
sheet_size = 200.0
handle_sketch = model.ConstrainedSketch(name='HandleSketch', sheetSize=sheet_size)
handle_sketch.CircleByCenterPerimeter(center=(0.0, 0.0), point1=(handle_radius, 0.0))

# Create the part
part = model.Part(name='Mallet', dimensionality=THREE_D, type=DEFORMABLE_BODY)
part.BaseSolidExtrude(sketch=handle_sketch, depth=handle_height)

# Obtain transform for top of handle
face = part.faces.findAt(((0.0, 0.0, handle_height),))[0]
edge = part.edges.findAt(((handle_radius, 0.0, handle_height),))[0]
transform = part.MakeSketchTransform(
  sketchPlane=face, sketchUpEdge=edge,
  sketchPlaneSide=SIDE1, origin=(0.0, 0.0, handle_height))

# Create sketch for head
head_width = 40.0
head_length = 20.0
head_height = 30.0
head_sketch = model.ConstrainedSketch(name='HeadSketch', sheetSize=sheet_size, 
  transform=transform)
head_sketch.rectangle(point1=(-head_width/2.0, -head_length/2.0), 
  point2=(head_width/2.0, head_length/2.0))

# Extrude head
part.SolidExtrude(sketchPlane=face,
  sketchUpEdge=edge, sketchPlaneSide=SIDE1,
  sketch=head_sketch, depth=head_height)
  
# Partition the part to separate the handle and head
datum_id = part.DatumPlaneByPrincipalPlane(principalPlane=XYPLANE, offset=handle_height).id
part.PartitionCellByDatumPlane(datumPlane=part.datums[datum_id], cells=part.cells)

# Create a set containing the handle cells
handle_cells = part.cells.findAt(((0.0, 0.0, handle_height / 2.0), ))
print(handle_cells[0].getSize())
part.Set(name='HandleSet', cells=handle_cells)

# Create a set containing the head cells
head_cells = part.cells.findAt(((0.0, 0.0, handle_height + head_height / 2.0), ))
print(head_cells[0].getSize())
part.Set(name='HeadSet', cells=head_cells)

# Create material: wood
wood_mat = model.Material(name='Wood')
wood_mat.Elastic(table=((10000.0, 0.3), ))

# Create material: rubber
rubber_mat = model.Material(name='Rubber')
rubber_mat.Elastic(table=((10.0, 0.49), ))

# Create sections
model.HomogeneousSolidSection(name='WoodSection', material='Wood')
model.HomogeneousSolidSection(name='RubberSection', material='Rubber')

# Assign sections to the sets
part.SectionAssignment(region=part.sets['HandleSet'], sectionName='WoodSection')
part.SectionAssignment(region=part.sets['HeadSet'], sectionName='RubberSection')  