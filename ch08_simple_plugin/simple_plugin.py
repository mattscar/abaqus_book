from abaqusGui import getAFXApp
import i18n

# Get the plug-in toolset
toolset = getAFXApp().getAFXMainWindow().getPluginToolset()

# Create an entry in the 'Plug-ins' menu
toolset.registerKernelMenuButton(
  moduleName='simple_kernel', functionName='list_models()',
  buttonText=i18n.tr('Simple Plug-in'),
  version='1.0', author='Abaqus Scripting Book')