import re
from flask import Flask, render_template, request, redirect, url_path_to_dict
import requests

NPM_NAME_REGEX = re.compile(r'^(@[a-z0-9-~][a-z0-9-._~]*/)?[a-z0-9-._~]+$')
API_URL = "https://registry.npmjs.org"

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    error = request.args.get('error')
    return render_template('index.html', error=error)

@app.route('/check', methods=['POST'])
def check_package():
    package_name = request.form.get('package_name', '').strip().lower()

    if not package_name:
        return redirect('/?error=Package name cannot be empty.')
    
    if not NPM_NAME_REGEX.match(package_name):
        return redirect('?/error=Invalid characters in package name.')
    
    target_url = f"{API_URL}/{package_name}"

    try: 
        response = requests.get(target_url, timeout=6.0)

        if response.status_code == 404:
            return redirect(f'/?error=Package "{package_name}" was not found in the registry')
        elif response.status_code != 200:
            return redirect('/?error=The registry returned an error. Please try again later.')
        
        data = response.json()

        versions_dict = data.get('versions', {})
        total_versions = len(versions_dict)

        latest_version_str = data.get('dist-tags', {}).get('latest', 'N/A')
        latest_version_data = versions_dict.get(latest_version_str, {})

        dependencies_dict = latest_version_data.get('dependencies', {})

        dep_count = len(dependencies_dict)

        author_info = data.get('author', {}).get('name', 'Unknown Author')
        bugs_url = data.get('bugs', {}).get('url', 'No issue tracker linked')
        license_info = latest_version_data.get('license', data.get('license', 'Not Specified'))

        payload = {
            "name": data.get('name'),
            "description": data.get('description', 'No description available.'),
            "latest_version": latest_version_str,
            "total_versions": total_versions,
            "dependency_count": dep_count,
            "dependencies": dependencies_dict,
            "author": author_info,
            "bugs_url": bugs_url,
            "license": license_info
        }

        return render_template('dashboard.html', pkg=payload)
        
    except requests.exceptions.Timeout:
        return redirect('/?error=The npm Registry took too long to respond. Connection timed out.')
    
    except requests.exceptions.RequestException:
        return redirect('/?error=Network error. Unable to contact the package registry.')
    
if __name__ =='__main__':
    app.run(debug=True, port=5000)