use super::models::{Position, Orientation, Rotation};

#[derive(PartialEq, Debug)]
pub struct Tractor {
    pub position: Position,
    pub orientation: Orientation,
}

impl Tractor {
    pub fn new() -> Self {
        Self {
            position: Position::default(),
            orientation: Orientation::North,
        }
    }

    pub fn update_position(&mut self, new_position: Position) {
        self.position = new_position;
    }

    pub fn update_orientation(&mut self, new_orientation: Orientation) {
        self.orientation = new_orientation;
    }

    pub fn rotate_tractor(&mut self, rotation: Rotation) {
        match rotation {
            Rotation::ClockWise => self.orientation = self.orientation.rotate_clock_wise(),
            Rotation::CounterClockWise => self.orientation = self.orientation.rotate_counter_clock_wise(),
        }
    }

    pub fn estimate_new_position(&self, n: i32) -> Position {
        self.position.move_position(n, self.orientation)
    }
}