#!/bin/bash

# Global Constants
declare -r SRC_DIR="src"
declare -r CONFIG_DIR="config"
declare -r CONFIG_FILE="app_config.yaml"

# A list of required tools, edit as required
declare -r TOOLS="git python"

# Global Variables
declare _confirm=1

check_tools() {
   echo "Checking for required tools..."
   for tool in $TOOLS
   do
       command -v $tool &> /dev/null && \
       ([ $_confirm -eq 1 ] && echo "$tool: OK" || true) || \
       (echo "$tool: MISSING"; exit 1);
   done
}

display_usage() {
   echo
   echo " Usage: "
   echo "   ./`basename $0` [ no argument | --checktools | --help | "
   echo "                --install | --runmain | --initialize_database ] "
   echo
   echo " Examples: "
   echo "   $0                       # Default: --checktools and --help"
   echo "   $0 --checktools          # Check for required tools"
   echo "   $0 --help                # Show this message"
   echo "   $0 --install             # python -m pipenv install && install --dev"
   echo "   $0 --runmain             # python -m pipenv run python $SRC_DIR/main.py"
   echo "   $0 --initialize_database # Drop and create the database"
   echo
}

default_action() {
   check_tools
   display_usage
}

runmain() {
   if [[ "$OSTYPE" == "linux-gnu"* ]]; then
       python3 -m pipenv run python3 $SRC_DIR/main.py -c $CONFIG_DIR/$CONFIG_FILE
   elif [[ "$OSTYPE" == "darwin"* ]]; then
       python3 -m pipenv run python3 $SRC_DIR/main.py -c $CONFIG_DIR/$CONFIG_FILE
    elif [[ "$OSTYPE" == "msys"* || "$OSTYPE" == "cygwin"* ]]; then
       python -m pipenv run python $SRC_DIR/main.py -c $CONFIG_DIR/$CONFIG_FILE
   else
       echo "Unknown execution environment. "
       echo "Edit build.sh and add your os type to the runmain() method"
   fi
}

install() {
   python -m pipenv install --dev
   python -m pipenv install
}

initialize_database() {
   cd database
   ./initialize_db.sh
   cd ..
}

process_arguments() {
   case $1 in
       --help) # Displays usage and help screen
           display_usage
           ;;
       --checktools) # Verifies required tools are installed
           check_tools
           ;;
       --runmain) # Run app
           runmain
           ;;
       --install) # Installs all packages listed in Pipfile
           install
           ;;
       --initialize_database) # Drops and creates the database
           initialize_database
           ;;
       *)
           default_action
   esac
}

main() {
   process_arguments "$1"
   exit 1
}

# Call main() with command line argumetns
main "$@"