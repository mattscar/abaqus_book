from abaqusGui import getAFXApp
import i18n

class IBeamForm(AFXForm):

  # Initialize the I-beam form
  def __init__(self, owner):

    # Construct the base class
    AFXForm.__init__(self, owner)

    # Command and keywords
    self.cmd = AFXGuiCommand(self, 'create_ibeam', 'gui_kernel')
    self.flange_width = AFXFloatKeyword(self.cmd, 'flange_width', True, 0.15)
    self.flange_thickness = AFXFloatKeyword(self.cmd, 'flange_thickness', True, 0.02)
    self.beam_height = AFXFloatKeyword(self.cmd, 'beam_height', True, 0.3)
    self.web_thickness = AFXFloatKeyword(self.cmd, 'web_thickness', True, 0.01)

  # Create dialog
  def getFirstDialog(self):
    return IBeamDB(self)

# Get the plug-in toolset
toolset = getAFXApp().getAFXMainWindow().getPluginToolset()

# Create an entry in the 'Plug-ins' menu
toolset.registerGuiMenuButton(object=IBeamForm(toolset),
  buttonText=i18n.tr('I-Beam Designer'),
  kernelInitString='import gui_kernel',  
  version='1.0', author='Abaqus Scripting Book',
  applicableModules = ['Part', 'Property', 'Assembly', 
    'Step', 'Interaction', 'Load', 'Mesh', 'Job'])