from abaqusGui import *
import os
import i18n

# Define class for dialog box
class IBeamDB(AFXDataDialog):

  def __init__(self, form):

    # Construct the base class
    AFXDataDialog.__init__(self, form, 
      i18n.tr('I-Beam Designer'), self.OK | self.CANCEL)

    # Create horizontal frame
    hframe = FXHorizontalFrame(self)

    # Display I-beam image in left-hand side
    plugin_dir = os.path.dirname(__file__)
    image_path = os.path.join(plugin_dir, 'images', 'ibeam.png')
    icon = afxCreatePNGIcon(image_path)
    FXLabel(hframe, text='', ic=icon)

    # Create vertical frame on right
    vframe = FXVerticalFrame(hframe, 
      opts=LAYOUT_FILL_Y | LAYOUT_FILL_X | PACK_UNIFORM_HEIGHT)

    # Create spinners for numeric data
    field_opts = LAYOUT_FILL_X | LAYOUT_FILL_Y
    AFXTextField(vframe, 12, i18n.tr('Flange Width (m): '), 
      form.flange_width, 0, opts=field_opts)
    AFXTextField(vframe, 12, i18n.tr('Flange Thickness (m): '), 
      form.flange_thickness, 0, opts=field_opts)
    AFXTextField(vframe, 12, i18n.tr('Beam Height (m): '), 
      form.beam_height, 0, opts=field_opts)
    AFXTextField(vframe, 12, i18n.tr('Web Thickness (m): '), 
      form.web_thickness, 0, opts=field_opts)
