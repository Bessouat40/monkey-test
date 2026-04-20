#[macro_use] extern crate rocket;
use rocket::State;
use tokio::sync::mpsc;
mod farm_manager;
mod field;
mod models;
mod tractor;

use crate::farm_manager::FarmManager;
use crate::models::Instruction;

#[post("/", data = "<raw_instruction>")]
async fn execute_instruction(
    raw_instruction: String, 
    queue: &State<mpsc::Sender<Instruction>>
) -> String {
    
    match Instruction::parse(&raw_instruction) {
        Ok(instruction) => {
            if queue.send(instruction).await.is_ok() {
                String::from("Instruction is waiting for execution...\n")
            } else {
                String::from("Error: Background worker is offline.\n")
            }
        }
        Err(e) => format!("Error: {}\n", e),
    }
}

#[rocket::main]
async fn main() -> Result<(), rocket::Error> {
    let (tx, mut rx) = mpsc::channel::<Instruction>(100);

    tokio::spawn(async move {
        let mut fm = FarmManager::new();

        while let Some(instruction) = rx.recv().await {
            fm.execute_instruction(instruction).await;
        }
    });

    let _ = rocket::build()
        .manage(tx)
        .mount("/", routes![execute_instruction])
        .launch()
        .await?;

    Ok(())
}