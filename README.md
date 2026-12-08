# SaigonBite

SaigonBite is an ASP.NET Core MVC application that demonstrates a hub-based food ordering and delivery workflow. Customers place and track orders, kitchen staff prepare them, shippers deliver them, administrators manage vouchers, and managers review reports.

## Features

- **Ordering:** browse hubs and menus, view hub load, get a price quote, apply a voucher, choose a payment method, and track or cancel an order.
- **Kitchen operations:** confirm or reject orders, update preparation status, mark orders ready, manage item availability, and configure a rain surcharge.
- **Delivery:** shippers accept ready orders, record pickup, confirm delivery, or report a failed delivery. Cash-on-delivery amounts are checked against the order total.
- **Voucher management:** create and edit vouchers, activate or deactivate them, and enforce their dates, limits, and discount rules.
- **Management reports:** view sales, order, delivery, and voucher figures for a selected period and hub.

## Technology

- C# and ASP.NET Core MVC on .NET 10
- SQLite through `Microsoft.Data.Sqlite`, with SQL schema and seed scripts
- xUnit tests for the use cases and integrated workflow

## Run locally

Install the [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0), then run these commands from the repository root:

```powershell
dotnet restore SaigonBite.slnx
dotnet test SaigonBite.slnx
dotnet run --project src/SaigonBite.Web/SaigonBite.Web.csproj
```

Open the HTTP address printed by `dotnet run` (the included HTTP launch profile uses `http://localhost:5148`). The start page lets you choose a seeded customer or staff role; no password login is implemented in this demo.

The application creates `src/SaigonBite.Web/App_Data/saigonbite.db` from `schema.sql` and `seed.sql` on first run. To recreate the database from the seed data, stop the application and run:

```powershell
dotnet run --project src/SaigonBite.Web/SaigonBite.Web.csproj -- --Database:Reset=true
```

**Reset note:** this deletes the existing local demo database and replaces it with the seed data.

## Code layout

```text
src/SaigonBite.Web/
  Controllers/       MVC request handling and use-case workflows
  Views/             Razor UI
  Domain/            Orders, delivery, vouchers, pricing, and business rules
  DataAccess/        SQLite access objects and database helpers
  Database/          schema.sql and seed.sql
  Integration/       Map and payment interfaces with mock implementations
  Infrastructure/    Current demo-user, role, clock, and formatting helpers
tests/SaigonBite.Tests/
  Use-case and integration tests
```

`SaigonBite.slnx` is the solution entry point. The database is local runtime data and is excluded from version control.

## Demo limitations

The map and payment integrations are mocks. Users select a seeded identity instead of authenticating with credentials, so this application is a course/demo system rather than a production-ready service.
