import contact

# Access parts
model = mdb.models['Model-1']
block_part = model.parts['Block']
plate_part = model.parts['Plate']

# Perform global seeding
block_part.seedPart(1.0)
plate_part.seedPart(5.0)

# Generate the mesh
block_part.generateMesh()
plate_part.generateMesh()

# Create job
job = mdb.Job('ContactJob', model)

# Generate input file for the simulation
job.writeInput()

# Submit job to Abaqus
job.submit()
