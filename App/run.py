import sys
from streamlit.web import cli as stcli

sys.argv = ["streamilit", "run", "part_1.py"]
sys.exit(stcli.main())