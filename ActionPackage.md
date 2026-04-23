# ActionPackage

`ActionPackage` holds the content for the draft of an App as well as each deployed version. This includes directory listing details, conversation configuration, and account linking.

## Table of contents

- [ActionPackage](#actionpackage)
  - [JSON representation](#json-representation)
  - [Fields](#fields)
- [Manifest](#manifest)
  - [JSON representation](#manifest-json-representation)
  - [Fields](#manifest-fields)
- [SurfaceRequirements](#surfacerequirements)
  - [JSON representation](#surfacerequirements-json-representation)
  - [Fields](#surfacerequirements-fields)
- [Capability](#capability)
  - [JSON representation](#capability-json-representation)
  - [Fields](#capability-fields)
- [Type](#type)
  - [JSON representation](#type-json-representation)
  - [Fields](#type-fields)
- [Entity](#entity)
  - [JSON representation](#entity-json-representation)
  - [Fields](#entity-fields)

## ActionPackage

### JSON representation

```json
{
  "manifest": {
    object (Manifest)
  },
  "accountLinking": {
    object (AccountLinking)
  },
  "actions": [
    {
      object (Action)
    }
  ],
  "types": [
    {
      object (Type)
    }
  ],
  "conversations": {
    string: {
      object (ConversationFulfillment)
    },
    ...
  },
  "locale": string
}
```

### Fields

| Field | Type | Description |
|---|---|---|
| `manifest` | `object (Manifest)` | The details of the App. This is where the directory listing is kept as well as other App identification like `displayName`. |
| `accountLinking` | `object (AccountLinking)` | The details for account linking on this App. |
| `actions[]` | `object (Action)` | List of actions the App is able to handle. |
| `types[]` | `object (Type)` | List of types defined by the developer. |
| `conversations` | `map (key: string, value: object (ConversationFulfillment))` | Map of conversations that can be shared across `Action` objects. For example, see `conversationName` in `Action.Fulfillment`. An object containing a list of `"key": value` pairs. Example: `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `locale` | `string` | The locale for this action package, represented by BCP-47 language strings such as `"en"`, `"en-US"`, `"fr"`, `"fr-CA"`, `"sr-Latn"`, `"zh-Hans"`, `"zh-Hans-CN"`, `"zh-Hant"`, `"zh-Hant-HK"`. This is required when an App supports more than one language. Each supported locale has its own `ActionPackage`. If no value is provided, the default locale of the agent is implied. |

## Manifest

The set of metadata for the App. The contents of this message are used in multiple contexts:

1. Actions on Google directory listing page.
2. Unique identification of an App for explicit invocation (`displayName`).
3. Content for other parts of an `ActionPackage` (`shortDescription` is used for display in `AccountLinking`; `displayName` is used in `actions` to show the App name to users).

This message is read-only. Fields are specified via the Actions console, not directly in the action package.

### Manifest JSON representation

```json
{
  "displayName": string,
  "invocationName": string,
  "enabledRegions": [
    string
  ],
  "disabledRegions": [
    string
  ],
  "shortDescription": string,
  "longDescription": string,
  "category": string,
  "smallSquareLogoUrl": string,
  "largeLandscapeLogoUrl": string,
  "companyName": string,
  "contactEmail": string,
  "termsOfServiceUrl": string,
  "privacyUrl": string,
  "sampleInvocation": [
    string
  ],
  "introduction": string,
  "testingInstructions": string,
  "voiceName": string,
  "externalVoiceName": string,
  "voiceLocale": string,
  "surfaceRequirements": {
    object (SurfaceRequirements)
  }
}
```

### Manifest Fields

| Field | Type | Description |
|---|---|---|
| `displayName` | `string` | The default display name for this App when no translation is available, e.g. `"Starbucks"`. Also used as a method for users to invoke this App (in addition to `invocationName`). Must be unique and phonetically very similar to `invocationName`. |
| `invocationName` | `string` | The unique name used to directly invoke this App in a voice (spoken) context. Policies require that the invocation name is phonetically very similar to `displayName`. |
| `enabledRegions[]` | `string` | AdWords criterion IDs for regions where the App is allowed based on the user's location of presence. See the [AdWords geotargeting documentation](https://developers.google.com/adwords/api/docs/appendix/geotargeting). |
| `disabledRegions[]` | `string` | AdWords criterion IDs for regions where the App is blocked based on the user's location of presence. See the [AdWords geotargeting documentation](https://developers.google.com/adwords/api/docs/appendix/geotargeting). |
| `shortDescription` | `string` | Default short description for the App when no translation is available. Limited to 80 characters. |
| `longDescription` | `string` | Default long description for the App when no translation is available. Limited to 4000 characters. |
| `category` | `string` | The category for the App. Must be one of the allowed categories listed in the Actions on Google console. |
| `smallSquareLogoUrl` | `string` | Small square image. Dimensions must be 192px by 192px. |
| `largeLandscapeLogoUrl` | `string` | Large landscape image. Dimensions must be 2208px by 1242px. |
| `companyName` | `string` | Name of the company that the App is associated with. |
| `contactEmail` | `string` | Contact email address to allow users to reach out regarding the App. |
| `termsOfServiceUrl` | `string` | URL to the Terms of Service for the App. |
| `privacyUrl` | `string` | URL to the App's privacy policy. |
| `sampleInvocation[]` | `string` | Sample invocation phrase displayed as part of the App description in the directory of all Apps. Only 5 values can be given. |
| `introduction` | `string` | Summary of what an App can do. Used for App introduction to users. Should be a verb phrase that completes a sentence like "You can use this App to...". |
| `testingInstructions` | `string` | Free-form testing instructions for the App reviewer. |
| `voiceName` | `string` | The voice name to be used. Example supported values: `male_1`, `male_2`, `female_1`, `female_2`. |
| `externalVoiceName` | `string` | External voice name for this agent. Does not contain locale information. |
| `voiceLocale` | `string` | Locale of the voice for this agent. If set to an empty string, it will be resolved to the user's locale at runtime. |
| `surfaceRequirements` | `object (SurfaceRequirements)` | A set of requirements for the Google Assistant client surface that must be met for the App to be triggered. |

## SurfaceRequirements

Contains a set of requirements for the client surface that must be met for the Agent to be triggered. If any requirement listed here is not met, the agent will not be triggered.

### SurfaceRequirements JSON representation

```json
{
  "minimumCapabilities": [
    {
      object (Capability)
    }
  ]
}
```

### SurfaceRequirements Fields

| Field | Type | Description |
|---|---|---|
| `minimumCapabilities[]` | `object (Capability)` | The minimum set of capabilities needed for the agent to function. If the surface is missing any of these, the agent will not be triggered. |

## Capability

Represents a requirement about the availability of a given capability.

### Capability JSON representation

```json
{
  "name": string
}
```

### Capability Fields

| Field | Type | Description |
|---|---|---|
| `name` | `string` | The name of the capability, e.g. `actions.capability.AUDIO_OUTPUT`. |

## Type

A type that can be referenced within an `Action`. These can be custom types unique to the action or common types defined by Google and referenced within the action.

### Type JSON representation

```json
{
  "name": string,
  "entities": [
    {
      object (Entity)
    }
  ],
  "isUserDefined": boolean
}
```

### Type Fields

| Field | Type | Description |
|---|---|---|
| `name` | `string` | Name of the custom type, in the format of `type`. |
| `entities[]` *(deprecated)* | `object (Entity)` | **Deprecated.** List of entities for this type. Each includes a key and list of synonyms. |
| `isUserDefined` | `boolean` | Whether the entities are user-defined (different for every user). |

## Entity

> **Deprecated.**

Each `Entity` is unique for this type. The key should be unique, and the list of synonyms is used for triggering.

### Entity JSON representation

```json
{
  "key": string,
  "synonyms": [
    string
  ]
}
```

### Entity Fields

| Field | Type | Description |
|---|---|---|
| `key` | `string` | Unique key for this item. |
| `synonyms[]` | `string` | List of synonyms which can be used to refer to this item. |
