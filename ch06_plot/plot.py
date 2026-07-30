from abaqus import session
from abaqusConstants import *

# Access the ODB file
odb = session.openOdb(name='ContactJob.odb', readOnly=True)

try:
  # Access the step in which the block slides
  step = odb.steps['SlidingStep']
  
  # Find the history region for the assembly
  history_region = step.historyRegions['Assembly ASSEMBLY']
  
  # Extract data for strain energy
  energy_data = history_region.historyOutputs['ALLSE'].data
    
  # Create the XY Data object in the Abaqus session
  strain_data = session.XYData(name='Strain Energy Plot', data=energy_data, 
    xValuesLabel='Time', yValuesLabel='Energy')
  
  # Create the XY curve
  strain_curve = session.Curve('StrainCurve', strain_data)
  
  # Configure the line style
  strain_curve.symbolStyle.setValues(show=ON, marker=FILLED_CIRCLE, size=2.5)
  strain_curve.lineStyle.setValues(show=ON, thickness=0.5)
  
  # Create XY plot
  if 'StrainPlot' not in session.xyPlots:
    strain_plot = session.XYPlot(name='StrainPlot')
  else:
    strain_plot = session.xyPlots['StrainPlot']
    
  # Access the first chart
  strain_chart = strain_plot.charts['Chart-1']
  
  # Assign the curve to the chart
  strain_chart.setValues(curvesToPlot=(strain_curve, ))
  
  # Access the current viewport and display the plot
  vp = session.viewports[session.currentViewportName]
  vp.setValues(displayedObject=strain_plot)

finally:
  odb.close()