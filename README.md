Added Feature: Suppliers Management REST API

As part of the final project requirements, a headless, decoupled **Suppliers Management REST API** was built and integrated into this inventory management system. This feature operates via a custom Flask Blueprint (`orders/supplier_api.py`) and interfaces with a new relational database entity (`Supplier` in `orders/models.py`).

 API Endpoint Specifications

All requests and responses use **JSON** format only.

| HTTP Method | Endpoint | Description | Success Code | Error Code(s) |
| :--- | :--- | :--- | :--- | :--- |
| **GET** | `/api/suppliers` | Fetches all registered system suppliers | `200 OK` | N/A |
| **GET** | `/api/suppliers/<id>` | Fetches a single supplier profile by ID | `200 OK` | `404 Not Found` |
| **POST** | `/api/suppliers` | Registers a new supplier (requires validation) | `201 Created` | `400 Bad Request` |
| **PUT** | `/api/suppliers/<id>` | Updates an existing supplier's details | `200 OK` | `404 Not Found` |
| **DELETE** | `/api/suppliers/<id>` | Permanently removes a supplier record | `200 OK` | `404 Not Found` |

### 🧪 How to Execute the Unit Test Suite

This feature is backed by an automated testing suite that uses an isolated, in-memory SQLite setup to ensure database integrity. To execute the tests and measure statement coverage metrics, open your active terminal and run:

```bash
pytest --cov=orders/supplier_api tests