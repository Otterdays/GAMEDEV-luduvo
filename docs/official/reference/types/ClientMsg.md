<!-- Source: https://docs.luduvo.com/reference/types/ClientMsg/ -->

# ClientMsg

Type

ClientMsg is an opaque handle returned by [`Net.ToClients`](../../Net/#ToClients) that identifies a typed server-to-client message. Pass it to [`Net.SendTo`](../../Net/#SendTo), [`Net.SendAll`](../../Net/#SendAll), [`Net.SendExcept`](../../Net/#SendExcept), or [`Net.SendNear`](../../Net/#SendNear) on the server, and to [`Net.On`](../../Net/#On) or [`Net.Once`](../../Net/#Once) on a client.
