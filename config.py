# Copyright (C) 2024 - 2025 HMS Industrial Network Solutions
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

# config.py

import sys
import os
import shutil


def get_base_dir():
    """Determines the base directory of the application."""
    if getattr(sys, "frozen", False):
        # Running as a bundled executable
        BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
    else:
        # Running in a normal Python environment
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    return BASE_DIR


BASE_DIR = get_base_dir()

def _resolve_binary(name):
    """Windows: use the bundled .exe. Linux/macOS: use the system binary from PATH."""
    if os.name == "nt":
        root = sys._MEIPASS if getattr(sys, "frozen", False) else BASE_DIR
        return os.path.join(root, "needed_binaries", f"{name}.exe")
    path = shutil.which(name)
    if not path:
        sys.exit(
            f"Error: '{name}' was not found in PATH. Install it first "
            f"(e.g. 'sudo apt install openssl openvpn' or 'sudo dnf install openssl openvpn')."
        )
    return path


# Paths to external binaries
OPENSSL_PATH = _resolve_binary("openssl")
OPENVPN_PATH = _resolve_binary("openvpn")

# Common certificate details (defaults)
COMMON_DETAILS = {
    "C": "US",
    "ST": "State",
    "L": "City",
    "O": "MyOrganization",
    "OU": "IT",
    "email_address": "admin@example.com",
}


def get_user_input(prompt, default):
    """Helper function to get input from user, with a default option."""
    user_input = input(f"{prompt} [{default}]: ")
    return user_input if user_input else default


def get_certificate_details():
    """Prompt user for certificate details or use defaults."""
    while True:
        c_code = get_user_input("Country Name (2 letter code)", COMMON_DETAILS["C"])
        if len(c_code) == 2 and c_code.isalpha():
            break
        else:
            print("Error: Country code must be exactly 2 letters. Please try again.")
    user_details = {
        "C": c_code,
        "ST": get_user_input(
            "State or Province Name (full name)", COMMON_DETAILS["ST"]
        ),
        "L": get_user_input("Locality Name (eg, city)", COMMON_DETAILS["L"]),
        "O": get_user_input("Organization Name (eg, company)", COMMON_DETAILS["O"]),
        "OU": get_user_input(
            "Organizational Unit Name (eg, section)", COMMON_DETAILS["OU"]
        ),
        "email_address": get_user_input(
            "Email Address", COMMON_DETAILS["email_address"]
        ),
    }
    return user_details
