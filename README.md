Arrow Flight test server
=======================

This folder contains a small Arrow Flight test server (Python) and a docker-compose to run it.

Run locally with Docker:

```bash
cd environment_arrowflight
docker-compose build
docker-compose up -d
```

The server will listen on port `8815` and expose a simple dataset named `sample`.

Quick client test (Python):

```python
import pyarrow.flight as fl

client = fl.FlightClient("grpc://localhost:8815")
descriptor = fl.FlightDescriptor.for_path("sample")
info = client.get_flight_info(descriptor)
endpoint = info.endpoints[0]
ticket = endpoint.ticket
reader = client.do_get(ticket)
table = reader.read_all()
print(table.to_pandas())
```
