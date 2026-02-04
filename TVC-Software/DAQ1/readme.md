# _Please follow the steps to create a virtual environment in use system_
***
**Python virtual environment** is used to create an isolated environment for Python project which 
contains interpreter, libraries, and scripts. You can create any number of virtual environments for your
projects with each having its own dependencies.
## **Step1 :** Update system 
To keep your Ubuntu 22.04 with the latest packages, run the following two apt commands:
> sudo apt update sudo apt upgrade 

## **Step2 :** Install pip for python3 
Before installing the virtual environment, let's install pip. Pip is a package manager which helps to install, uninstall and upgrade packages for your projects. 
> sudo apt-get install python3-pip 

## **Step3 :** Create virtual environment for python 3
Venv command is used in Python to create the virtual environment. The venv package is available in Ubuntu repository.

* ### First install venv package using the following command : 
> sudo apt-get install python3-venv

* ### Now, to create a virtual environment, type:
> python3 -m venv my_env_project

_The above command creates a directory named 'my_env_project' in the current directory, which contains pip, interpreter, scripts, and libraries._ 

* ### You can now activate the virtual environment, type:
> source my_env_project/bin/activate
> 
_Command prompt would change to your environment and will look as shown:_
> (my_env_project) linuxopsys@ubuntu:~$

## **Step4:** Verify Virtual Environment
* Run python command inside virtual environment to open the interpreter:
>(my_env_project) linuxopsys@ubuntu:~$ python3

### output
>   Python 3.10.6 (main, Nov 14 2022, 16:10:14) [GCC 11.3.0] on linux
    Type "help", "copyright", "credits" or "license" for more information.

* To install a package inside the virtual environment, for example I am installing NumPy package:
> (my_env_project) linuxopsys@ubuntu:~$ pip install numpy --user

If you are getting below error
> "ERROR: Can not perform a '--user' install. User site-packages are not visible in this virtualenv."

#### ___--> Set include-system-site-packages to true in pyvenv.cfg file.___
* To execute the script, type:
> (my_env_project) linuxopsys@ubuntu:~$ python script.py

The script is being executed inside the virtual environment called named my_env_project.

## **Step5:** Delete Virtual environment
To exit from virtual environment use exit or Ctrl+d command. To **delete a virtual environment** run the following command:
> (my_env_project) linuxopsys@ubuntu:~$ deactivate

The above command won't remove my_env_project directory, simply use rm command to delete it.
# _Project setup_ 
___
## **Step1:** Move the project files to your virtual environment
Location of your venv at dir: 
> linuxopsys@ubuntu:~$ /home/pi/.virtualenvs/my_env_project
> 
Move your project files to created venv [_**my_env_project**_]
## **Step2:** activate your virtualenv
> linuxopsys@ubuntu:~$ workon my_env_project

**Output**
> (my_env_project) linuxopsys@ubuntu:~$ 
## **Step3:** Install all the requirements module 
* cd to the directory where requirements.txt is located
> (my_env_project) linuxopsys@ubuntu:~$ cd RPI/

* Run the installation command to start 
> (my_env_project) linuxopsys@ubuntu:~$ pip3 install -r requirements.txt

It will install all the requirements needed for your project
* Now run main Script 
> (my_env_project) linuxopsys@ubuntu:~$ python3 main.py [**args]

Know more about pip3
> (my_env_project) linuxopsys@ubuntu:~$ pip3 install --help

