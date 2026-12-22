# transmission_prioritization

adjusting priorities for transmission via python and transmissionrpc

## prerekvizity

- nainstalované transmission
- povolená vzdálená správa na localhostu
- ověření jménem a heslem

## instalace

```bash
mkdir ~/github -p
git clone https://github.com/jiri001meitner/transmission_prioritization \
  ~/github/transmission_prioritization
~/github/transmission_prioritization/install.sh
```

### formát souboru ~/.config/transmission/pass.json

```text
{
"username": "username",
"password": "changeme"
}
```

### formát souboru ~/.config/transmission/unwanted.json

```text
{
"unwanted":
[
".txt",
".nfo",
".exe"
]
}
```
