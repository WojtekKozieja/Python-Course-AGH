from datetime import datetime
from time import sleep

from python1course.zajecia07.utils.logging import get_logger

logger = get_logger(__name__)


class Incident:
    __slots__ = [
        "datetime",
        "description",
        "id",
        "incident_status",
        "location",
        "phone_number",
        "priority",
        "reporter_name",
    ]
    __max_id = 0

    def __init__(
        self,
        description,
        priority,
        reporter_name,
        phone_number,
        location,
        incident_status="reported",
    ):
        self.id = self.get_next_id()
        self.datetime = datetime.now()
        self.description = description
        self.priority = priority
        self.reporter_name = reporter_name
        self.phone_number = phone_number
        self.location = location
        self.incident_status = incident_status

    def __repr__(self):
        return f"Incident(id={self.id!r}, description={self.description!r})"

    # def __str__(self):
    #    return f"Incident {self.id}: {self.description}"

    @classmethod
    def get_next_id(cls):
        Incident.__max_id += 1
        logger.info("sukces")
        return Incident.__max_id

    @classmethod
    def reset_id_counter(cls):
        Incident.__max_id = 0
        logger.info("sukces")

    @staticmethod
    def validate_priority(priority):
        if (
            priority == "low"
            or priority == "medium"
            or priority == "high"
            or priority == "critical"
        ):
            logger.info("sukces")
            return 1
        else:
            logger.error("wrong validate")
            print("ERROR: validate priority")
            return 0

    def get_age_in_minutes(self):
        difference = datetime.now() - self.datetime
        minutes = difference.total_seconds() / 60
        return minutes

    def update_status(self, new_status):
        self.incident_status = new_status
        logger.info("sukces")

    def __str__(self):
        return (
            f"ID: {self.id}, datetime: {self.datetime}, description: "
            f"{self.description}, priority: {self.priority}, "
            f"reporter_name: {self.reporter_name}, phone_number: {self.phone_number}, "
            f"incident: {self.incident_status}"
        )


if __name__ == "__main__":
    incident = Incident(
        "Fire in building",
        priority="critical",
        reporter_name="John Doe",
        phone_number="123456789",
        location=(25, 23),
    )

    print(incident.incident_status)  # "reported" - domyślny status przy tworzeniu
    sleep(10)
    print(
        f"czas od zgloszenia: {incident.get_age_in_minutes()}"
    )  # Liczba minut od zgłoszenia

    # Aktualizacja statusu
    incident.update_status("assigned")  # Karetka została przydzielona
    print(incident.incident_status)
    incident.update_status("in_progress")  # Karetka jest w drodze/na miejscu
    print(incident.incident_status)
    incident.update_status("resolved")  # Incydent został obsłużony
    print(incident.incident_status)
