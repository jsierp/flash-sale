  db = db.getSiblingDB("flashsale");

  db.createCollection("events");
  db.createCollection("orders");
  db.createCollection("reservations");
  db.createCollection("idempotency_keys");

  db.events.createIndex({ event_id: 1 }, { unique: true });
  db.orders.createIndex({ order_id: 1 }, { unique: true });
  db.reservations.createIndex({ reservation_id: 1 }, { unique: true });
  db.idempotency_keys.createIndex({ key: 1 }, { unique: true });
  db.reservations.createIndex({ expires_at: 1 }, { expireAfterSeconds: 0 });

  db.events.insertMany([
    {
      event_id: "event-1",
      name: "Flash Arena Finals",
      venue: "Arena A",
      total_tickets: 100,
      available_tickets: 100,
      starts_at: new Date("2026-06-01T18:00:00Z"),
      price: 75
    },
    {
      event_id: "event-2",
      name: "Midnight Drop Show",
      venue: "Arena B",
      total_tickets: 50,
      available_tickets: 50,
      starts_at: new Date("2026-06-10T20:00:00Z"),
      price: 120
    }
  ]);
