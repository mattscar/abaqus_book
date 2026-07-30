from abaqus import mdb

# List all models in the database
def list_models():
  for model_name in mdb.models.keys():
    print("Model: " + model_name)
