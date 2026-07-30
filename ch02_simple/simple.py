from abaqus import mdb

# Set model name
model_name = 'SimpleModel'

# Create model if it doesn't already exist
if model_name not in mdb.models:
    
    # Create new model
    simple_model = mdb.Model(name=model_name)
    
    # Display output
    print(f"Model '{model_name}' created.")
    
else:
    
    # Display output
    print(f"Model '{model_name}' already exists.")