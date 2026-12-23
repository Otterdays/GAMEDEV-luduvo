<!-- Source: https://docs.luduvo.com/reference/types/ServerMsg/ -->

# ServerMsg

Type

ServerMsg is an opaque handle returned by [`Net.ToServer`](../../Net/#ToServer) that identifies a typed client-to-server message. Pass it to [`Net.Send`](../../Net/#Send) on a client and to [`Net.On`](../../Net/#On) or [`Net.Once`](../../Net/#Once) on the server.
