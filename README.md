# Autonomous Document Processor

An intelligent AI-powered document processing system leveraging LLMs, OCR, and agentic workflows for automated document analysis, extraction, and classification.

## 🚀 Features

- **OCR Engine**: Multi-format document recognition with Tesseract and Azure Document Intelligence
- **LLM-Powered Analysis**: Integration with OpenAI, Anthropic, and Google Gemini
- **Metadata Extraction**: Automatic extraction of document metadata and entities
- **Batch Processing**: Process multiple documents simultaneously
- **Document Classification**: Intelligent categorization using agentic reasoning
- **REST API**: Full-featured FastAPI endpoints for document processing
- **Docker Support**: Containerized deployment for cloud environments
- **Async Operations**: Non-blocking I/O for high-performance processing

## 📋 Prerequisites

- Python 3.11+
- Docker & Docker Compose
- tesseract-ocr
- Uvicorn ASGI server

## 🔧 Installation

### Local Setup

```bash
# Clone the repository
git clone https://github.com/Neuro-kiran/autonomous-doc-processor.git
cd autonomous-doc-processor

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn main:app --reload
```

### Docker Setup

```bash
# Build and run with Docker Compose
docker-compose up -d

# Or build manually
docker build -t doc-processor .
docker run -p 8000:8000 doc-processor
```

## 📚 API Endpoints

### Health Check
```bash
GET /health
```

### Process Single Document
```bash
POST /process-document
Content-Type: multipart/form-data

{
  "file": <binary_file>,
  "request": {
    "document_type": "invoice",
    "extract_metadata": true,
    "perform_analysis": true,
    "language": "en"
  }
}
```

### Batch Processing
```bash
POST /batch-process
Content-Type: multipart/form-data

{
  "files": [<file1>, <file2>, ...]
}
```

### Job Status
```bash
GET /job-status/{request_id}
```

## 🏗️ Project Structure

```
autonomous-doc-processor/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── Dockerfile             # Container image definition
├── docker-compose.yml     # Multi-container orchestration
├── processors/            # Document processing modules
│   ├── document_processor.py
│   ├── ocr_engine.py
│   └── metadata_extractor.py
├── agents/               # Agentic AI logic
│   ├── doc_agent.py
│   ├── analyzer.py
│   └── reasoner.py
├── config/              # Configuration management
│   ├── settings.py
│   └── constants.py
└── utils/              # Utility functions
    ├── logger.py
    ├── validators.py
    └── helpers.py
```

## 🤖 Agent Architecture

The document processor uses an autonomous agent pattern:

1. **Document Analyzer Agent** - Analyzes document structure and content
2. **Metadata Extractor Agent** - Extracts key information and entities
3. **Classification Agent** - Categorizes documents intelligently
4. **Reasoner Agent** - Applies business logic and validation

## 🔐 Configuration

Create a `.env` file in the root directory:

```env
# API Configuration
HOST=0.0.0.0
PORT=8000
LOG_LEVEL=INFO

# LLM Configuration
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here

# Document Processing
MAX_FILE_SIZE=50MB
SUPPORTED_FORMATS=pdf,docx,xlsx,jpg,png
```

## 📊 Performance

- Document Processing: < 5 seconds for average PDF
- Batch Processing: 100 documents in < 2 minutes
- Memory Usage: ~512MB baseline
- CPU Optimization: Uses async I/O and multiprocessing

##  🚢 Deployment

### AWS EC2
```bash
# Install dependencies
sudo apt-get update && apt-get install -y python3.11 tesseract-ocr

# Deploy using systemd
sudo cp doc-processor.service /etc/systemd/system/
sudo systemctl start doc-processor
```

### Kubernetes
```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/configmap.yaml
```

## 🧪 Testing

```bash
# Run unit tests
pytest tests/unit -v

# Run integration tests
pytest tests/integration -v

# Run with coverage
pytest --cov=processors --cov=agents tests/
```

## 📈 Monitoring

- **Prometheus Metrics**: `/metrics` endpoint
- **Health Checks**: Built-in liveness and readiness probes
- **Structured Logging**: JSON-formatted logs with correlation IDs
- **Error Tracking**: Integration with Sentry

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👤 Author

**Kiran Marne**
- GitHub: [@Neuro-kiran](https://github.com/Neuro-kiran)
- Email: marne.kiran44@gmail.com

## 🙏 Acknowledgments

- OpenAI for GPT models
- Anthropic for Claude
- Google for Gemini
- Tesseract-OCR team
- FastAPI community
