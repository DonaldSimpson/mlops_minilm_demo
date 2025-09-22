.PHONY: help build run train clean health-check

help: ## Show this help message
	@echo "MLOps MiniLM Demo - Available Commands:"
	@echo "========================================"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

build: ## Build Docker image
	docker-compose build

run: ## Run full demo with MLflow UI (recommended)
	docker-compose up

demo: ## Run quick demo (training only, exits cleanly)
	docker-compose --profile demo up demo

train: ## Run training only (no UI)
	docker-compose --profile train up train-only

download-model: ## Pre-download model to cache (run once for faster subsequent runs)
	mkdir -p ./cache
	docker run --rm -v $(PWD)/cache:/root/.cache/huggingface mlops-minilm-demo:latest python download_model.py

clean: ## Clean up Docker containers and images
	docker-compose down
	docker system prune -f

health-check: ## Run health check locally
	python health_check.py

install: ## Install dependencies locally
	pip install -r requirements.txt

test-local: ## Test the demo locally
	python train_light.py

test-light: ## Test the lightweight demo locally
	python train_light.py
