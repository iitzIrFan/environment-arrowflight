import pyarrow as pa
import pyarrow.flight as fl


class SimpleFlightServer(fl.FlightServerBase):
    def __init__(self, location):
        super().__init__(location=location)
        self._table = pa.table({
            "id": pa.array([1, 2, 3], type=pa.int64()),
            "name": pa.array(["alice", "bob", "eve"], type=pa.string()),
        })

    def get_flight_info(self, context, descriptor):
        schema = self._table.schema
        endpoints = [fl.FlightEndpoint(ticket=b"sample", locations=[self.location])]
        return fl.FlightInfo(schema, descriptor, endpoints, self._table.num_rows, -1)

    def do_get(self, context, ticket):
        return fl.RecordBatchStream(self._table)


if __name__ == "__main__":
    location = fl.Location.for_grpc_tcp("0.0.0.0", 8815)
    server = SimpleFlightServer(location)
    print("Starting Arrow Flight test server on 0.0.0.0:8815")
    server.serve()
