import torch
import torch.nn as nn
import numpy as np

class CodeCNN(nn.Module):
    def __init__(self, vocab_size=1000, embedding_dim=64, num_classes=2):
        super(CodeCNN, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.conv1 = nn.Conv1d(embedding_dim, 128, kernel_size=5)
        self.pool = nn.AdaptiveMaxPool1d(1)
        self.fc = nn.Linear(128, num_classes)
        self.softmax = nn.LogSoftmax(dim=1)

    def forward(self, x):
        # x shape: (batch_size, seq_len)
        x = self.embedding(x) # (batch, seq, emb)
        x = x.permute(0, 2, 1) # (batch, emb, seq) for Conv1d
        x = torch.relu(self.conv1(x))
        x = self.pool(x).squeeze(2)
        x = self.fc(x)
        return self.softmax(x)

class SecurityScanner:
    def __init__(self):
        self.model = CodeCNN()
        # In a real scenario, we would load a pre-trained model here
        # self.model.load_state_dict(torch.load('security/models/code_cnn.pth'))
        self.model.eval()
        self.vocab = {'def': 1, 'import': 2, 'os': 3, 'system': 4, 'eval': 5, 'exec': 6, 'password': 7}

    def _tokenize(self, code_snippet):
        # Very simple tokenizer for demo
        tokens = code_snippet.lower().split()
        indices = [self.vocab.get(t, 0) for t in tokens]
        # Pad or truncate to fixed length
        max_len = 50
        if len(indices) < max_len:
            indices += [0] * (max_len - len(indices))
        else:
            indices = indices[:max_len]
        return torch.tensor([indices], dtype=torch.long)

    def scan_code(self, code_snippet):
        """Scans a code snippet for vulnerabilities."""
        # Heuristic check for demo purposes (since model is untrained)
        if "eval(" in code_snippet or "os.system" in code_snippet or "password =" in code_snippet:
            return {"is_secure": False, "confidence": 0.95, "issue": "Dangerous function or credential leak detected"}
        
        # Model inference (mocking the behavior for now as we don't have a trained model)
        # inputs = self._tokenize(code_snippet)
        # with torch.no_grad():
        #     outputs = self.model(inputs)
        #     pred = torch.argmax(outputs, dim=1).item()
        
        return {"is_secure": True, "confidence": 0.99, "issue": None}

if __name__ == "__main__":
    scanner = SecurityScanner()
    print(scanner.scan_code("def foo(): print('hello')"))
    print(scanner.scan_code("def run(): os.system('rm -rf /')"))
