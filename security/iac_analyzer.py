import yaml
import json

class IaCAnalyzer:
    def __init__(self):
        pass

    def scan_kubernetes_manifest(self, content):
        """Scans a Kubernetes manifest for security best practices."""
        issues = []
        try:
            manifest = yaml.safe_load(content)
            if not manifest:
                return issues
            
            # Check for privileged containers
            if self._check_nested_key(manifest, ['spec', 'template', 'spec', 'containers']):
                containers = manifest['spec']['template']['spec']['containers']
                for c in containers:
                    if self._check_nested_key(c, ['securityContext', 'privileged']) and c['securityContext']['privileged']:
                        issues.append(f"Container '{c['name']}' is running in privileged mode.")
            
            # Check for missing resource limits
            if self._check_nested_key(manifest, ['spec', 'template', 'spec', 'containers']):
                containers = manifest['spec']['template']['spec']['containers']
                for c in containers:
                    if not self._check_nested_key(c, ['resources', 'limits']):
                        issues.append(f"Container '{c['name']}' has no resource limits defined.")
                        
        except Exception as e:
            issues.append(f"Failed to parse manifest: {str(e)}")
            
        return issues

    def _check_nested_key(self, data, keys):
        for k in keys:
            if isinstance(data, dict) and k in data:
                data = data[k]
            elif isinstance(data, list):
                # Simple handling for lists - just check first item or skip
                return False 
            else:
                return False
        return True

if __name__ == "__main__":
    analyzer = IaCAnalyzer()
    k8s_yaml = """
    apiVersion: v1
    kind: Pod
    metadata:
      name: myapp
    spec:
      template:
        spec:
          containers:
          - name: nginx
            image: nginx
            securityContext:
              privileged: true
    """
    print(analyzer.scan_kubernetes_manifest(k8s_yaml))
