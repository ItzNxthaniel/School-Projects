mod handlers;
mod objects;

use crate::handlers::data_handler::*;

fn main() {
    let my_handler: DataHandler<TicketDataHandler> = DataHandler::test("test", TicketDataHandler {});
}