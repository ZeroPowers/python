class RoboticCategory:
    _next_id = 1 

    def __init__(self, name, description, parent_category=None, similar_categories=None):
        self._object_type = "TYPE_CATEGORY"
        self._id = RoboticCategory._next_id
        RoboticCategory._next_id += 1
        self._name = name
        self._description = description
        self._parent_category = parent_category
        self._similar_categories = similar_categories if similar_categories else []

    @property
    def object_type(self):
        return self._object_type

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.isalnum() or len(value) > 32:
            raise ValueError("Invalid name. It must be alphanumeric and up to 32 characters.")
        self._name = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not isinstance(value, str) or len(value) > 256:
            raise ValueError("Invalid description. It must be up to 256 characters.")
        self._description = value

    @property
    def parent_category(self):
        return self._parent_category

    @parent_category.setter
    def parent_category(self, value):
        if not isinstance(value, RoboticCategory):
            raise ValueError("Invalid parent category. It must be an instance of RoboticCategory.")
        self._parent_category = value

    @property
    def similar_categories(self):
        return self._similar_categories

    @similar_categories.setter
    def similar_categories(self, value):
        if not all(isinstance(category, RoboticCategory) for category in value):
            raise ValueError("Invalid similar categories. All elements must be instances of RoboticCategory.")
        self._similar_categories = value

category1 = RoboticCategory("Robot Arm", "A robotic arm for industrial applications")
category2 = RoboticCategory("Mobile Robot", "Autonomous mobile robots for logistics")

category1.name = "New Robot Arm"
category1.description = "An updated robotic arm for industrial applications"
category1.parent_category = category2
category1.similar_categories = [category2]

print(category1.id)
print(category1.name)
print(category1.description)
print(category1.parent_category.name if category1.parent_category else "No parent category")
print([similar_category.name for similar_category in category1.similar_categories])
