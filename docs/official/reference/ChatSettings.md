<!-- Source: https://docs.luduvo.com/reference/ChatSettings/ -->

# ChatSettings

Class · server and client scripts

ChatSettings is the replicated world singleton at [`World.ChatSettings`](../World/#ChatSettings) controlling whether the built-in chat bar and chat log accept player messages.

> **Example**

```luau
-- Server script.
World.ChatSettings.Enabled = true
print(World.ChatSettings.Enabled)
```

## Enabled
Property

```luau
Enabled: boolean
```

Enabled toggles built-in player chat on and off. Writes happen on the server and replicate to clients.

**Default** `true`
