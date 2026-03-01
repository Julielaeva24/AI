
# PURPOSE: The function retrieves the following 3 command line inputs 
#          from the user using the Argparse Python module. If the user fails to 
#          provide some or all of the 3 inputs, then the default values are
#          used for the missing inputs. Command Line Arguments:
#     1. Image Folder as --dir with default value 'pet_images'
#     2. CNN Model Architecture as --arch with default value 'vgg'
#     3. Text File with Dog Names as --dogfile with default value 'dognames.txt'
#
##
# Imports python modules
import argparse
 
def get_input_args(in_args=None):
    """
    Retrieves and parses the 3 command line arguments provided by the user when
    they run the program from a terminal window. This function uses Python's 
    argparse module to created and defined these 3 command line arguments. If 
    the user fails to provide some or all of the 3 arguments, then the default 
    values are used for the missing arguments. 
    Command Line Arguments:
      1. Image Folder as --dir with default value 'pet_images'
      2. CNN Model Architecture as --arch with default value 'vgg'
      3. Text File with Dog Names as --dogfile with default value 'dognames.txt'
    This function returns these arguments as an ArgumentParser object.
    Parameters:
     in_args (list or None) - optional list of strings to parse; if None the
         arguments are taken from ``sys.argv`` which is what argparse does by
         default. Passing a list is useful when calling the function from a
         notebook or other programmatic context where you don't want to
         consume the notebook's own command-line options.
    Returns:
     Namespace - data structure that stores the command line arguments object  
    """
    
    parser = argparse.ArgumentParser()
    
    parser.add_argument('--dir', type = str, default = 'pet_images/', help = 'path to the folder of pet images')
    parser.add_argument('--arch', type = str, default = 'vgg', help = 'CNN model architecture to use for image classification')
    parser.add_argument('--dogfile', type = str, default = 'dognames.txt', help = 'text file that contains dognames')
    
    
    return parser.parse_args(in_args)
