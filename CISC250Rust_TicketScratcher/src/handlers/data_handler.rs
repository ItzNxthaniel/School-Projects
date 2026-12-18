use crate::objects::user::*;
use crate::objects::ticket::*;

pub struct UserDataHandler {

}

pub struct TicketDataHandler {

}

trait DataHandler<T> {
    fn gen_test(message: &str, data_type: T) {
        println!("{message}");
    }
}

// pub struct UserDataHandler {
//     users: Vec<User>
// }
// pub struct TicketDataHandler {}
//
// pub struct DataHandler<T> {
//     data_type: T
// }
//
// impl<T> DataHandler<T> {
//     pub fn test(message: &str, data_type: T) -> Self {
//         Self {
//             data_type
//         }
//     }
// }
//
// impl DataHandler<TicketDataHandler> {
//     pub fn test_ticket(message: &str) {
//         println!("Ticket message: {}", message);
//     }
// }
//
// impl DataHandler<UserDataHandler> {
//     pub fn test_user(message: &str) {
//         println!("User message: {}", message);
//     }
// }