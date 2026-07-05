init python:

    class Skill:

        def __init__(
            self,
            name,
            power,
            cost,
            resource_type,
            description
        ):

            self.name = name

            self.power = power

            self.cost = cost

            self.resource_type = (
                resource_type
            )

            self.description = (
                description
            )


    power_strike = Skill(

        name="Power Strike",
        power=1.5,
        cost=10,
        resource_type="stamina",
        description=
            "A powerful physical strike."
    )

    fireball = Skill(
        name="Fireball",
        power=2.0,
        cost=8,
        resource_type="mp",
        description=
            "A powerful magic attack."
    )


