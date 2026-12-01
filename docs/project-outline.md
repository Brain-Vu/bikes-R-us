# Bikes R Us — Frontend Implementation Specification

## 1. Project Overview

Bikes R Us is a web application designed for cyclists to research bike components, build and customize bikes digitally, share their creations, and interact with a cycling community.

The application should combine a bike-building tool, a personal profile system, and a community forum where users can share posts, participate in groups, and discover content from other cyclists.

The goal is to build a polished, modern, interactive frontend that feels like a functional application rather than a static mockup.

## 2. General Implementation Requirements

- Implement frontend features exclusively.
- Use React for the frontend.
- Do not implement a backend, database, database connections, API endpoints, or server-side logic.
- Use mock data and frontend state to simulate application functionality.
- Do not attempt to connect to Firebase or any other backend service.
- Organize the code into reusable components and maintainable modules.
- Design the frontend so that a backend can be integrated in the future.
- Ensure the application is responsive across desktop, tablet, and mobile.
- Use realistic mock data rather than placeholder text wherever possible.

## 3. Data Model and ERD

Use the provided ERD as the reference for the application's data structures and relationships. Simulate these relationships using frontend state and mock data.

### 3.1 User

A user has the following attributes:

- Username (primary key)
- Bike interest
- Experience level
- Bike discipline
- Privacy setting

Users should be able to view and edit their profile information through the frontend.

### 3.2 Bike Part

Bike parts represent components that users can incorporate into their bike creations.

Each bike part contains:

- Part ID
- Brand
- Type
- Material
- Size

Bike parts are categorized into specialized types:

#### Steering
- Part ID
- Threads

#### Tire
- Part ID
- Width
- Tube type

The specialized categories should extend the general bike part information and be reflected in the component catalog and bike builder.

Use mock data to populate the parts catalog.

### 3.3 Creation (Bike Build)

A Creation represents a bike built and saved by a user.

Each Creation contains:

- Creation ID
- Creator (username)
- Name

A Creation references bike parts through a Part List relationship.

### 3.4 Part List

The Part List associates bike parts with a Creation.

Each entry contains:

- Creation ID
- Part ID

A Creation may contain multiple bike parts. A bike part may be referenced by multiple Creations.

The frontend should simulate this many-to-many relationship.

### 3.5 Post

Each Post contains:

- Post ID
- Title
- Description
- Media link
- Poster (image used as the post's thumbnail/cover)
- Group ID (optional)
- Search tag 1 (optional)
- Search tag 2 (optional)
- Search tag 3 (optional)

Posts are published by users.

Posts may optionally be associated with a group. Posts associated with a group should be displayed within that group's page.

### 3.6 Group

Each Group contains:

- Group ID
- Creator (username)
- Group name
- Icon

Groups can have multiple members and posts.

### 3.7 Member

Member represents the relationship between a User and a Group.

Each membership contains:

- Username
- Group ID

Users may join multiple groups, and groups may have multiple members.

## 4. Required Features

### 4.1 Account Creation, Login, and Profiles

Implement frontend interfaces for account creation, login, and profile management.

#### Account Creation

Users should be able to create a profile with:

- Username
- Bike interests
- Experience level
- Bike discipline
- Privacy settings

The account creation interface should provide intuitive controls such as dropdowns, selection chips, or multi-select options where appropriate.

#### Login

- Initially prompt the user to log in using their username.
- Simulate login using frontend state.
- Allow users to select an existing mock account or enter a username to simulate logging in.
- Do not implement real authentication.

#### User Profile

Users should have a profile page displaying:

- Username
- Bike interests
- Experience level
- Bike discipline
- Privacy setting
- Bike creations
- Posts

Users should be able to edit their profile information through an edit profile interface.

Privacy settings should be represented in the UI and simulated using frontend state. The interface should communicate the user's visibility preferences.

### 4.2 Bike Builder

Implement an interactive bike-building interface.

#### Bike Creation

Users should be able to:

- Create a new bike.
- Give their bike a name.
- Browse available bike parts.
- Add parts to their build.
- Swap or replace existing parts.
- Remove parts from their build.
- View their current selection.
- Save their bike creation.
- Reopen and edit previously saved creations.

#### Bike Parts Catalog

The application should display a catalog of available bike parts using mock data.

Each part should display relevant attributes, including:

- Brand
- Type
- Material
- Size
- Specialized attributes when applicable

Steering parts should display their thread information.

Tire parts should display their width and tube type.

#### Part Selection and Filtering

Users should be able to:

- Browse the catalog.
- Search for components.
- Filter components by type.
- Filter components by brand, material, size, or other relevant attributes where appropriate.
- View details about a component.
- Select a component to add to their bike.

#### Bike Build Interface

The bike builder should provide an intuitive way to view the current build and its selected components.

Clearly distinguish between selected parts and available parts.

When a user swaps, removes, or adds a part, the displayed build should update immediately.

Saving a build should persist it in frontend state for the current simulated session.

### 4.3 Bike Creations and Sharing

Users should be able to browse their own saved bike creations.

Implement:

- A creations gallery.
- Individual creation detail pages.
- Creation editing.
- Creation deletion.
- Creation ownership displayed using the creator's username.
- Displaying the components associated with a creation.
- A way to share or showcase creations through the community interface.

Each creation should display its name and associated parts.

### 4.4 Community Feed

Implement a community feed inspired by Reddit.

The feed should allow users to discover and browse posts from the community.

Each post should display:

- Title
- Description or preview
- Poster image
- Author username
- Search tags
- Associated group, if applicable

#### Feed Functionality

Users should be able to:

- Browse posts.
- Search posts.
- Filter posts using search tags.
- View individual post details.
- Navigate to the author's profile.
- Navigate to an associated group.
- Create new posts.
- Edit their own posts.
- Delete their own posts.

Use frontend state to simulate all post interactions.

### 4.5 Post Creation

Implement a post creation interface.

Users should be able to create a post containing:

- Title
- Description
- Media link
- Up to three search tags
- Poster image
- Optional associated group

The interface should support editing and deleting posts created by the simulated current user.

The poster should function as a thumbnail or cover image for the post.

Allow users to preview their post before publishing.

### 4.6 Groups and Community Pages

Implement group functionality based on the ERD.

#### Group Discovery

Users should be able to:

- Browse available groups.
- View group names and icons.
- View group details.
- View group members.
- View posts associated with a group.
- Join and leave groups.

#### Group Creation

Users should be able to create groups with:

- Group name
- Icon

The currently simulated user should be recorded as the group creator in frontend state.

#### Group Pages

Each group should have a dedicated page displaying:

- Group name
- Group icon
- Group creator
- Member count
- Members
- Posts associated with the group

Users should be able to join or leave a group.

Groups should be represented through frontend state and mock data.

### 4.7 Community Navigation

Provide navigation between:

- Community feed
- Group discovery
- Individual group pages
- User profiles
- Bike creations
- Bike builder
- Post details

The navigation should feel cohesive and intuitive.

## 5. Interface and Design Requirements

### 5.1 General Design

Create a modern, visually polished cycling-themed application.

The design should feel appropriate for a cycling community and bike enthusiast platform rather than a generic CRUD application.

Prioritize:

- Clear visual hierarchy.
- Intuitive navigation.
- Consistent spacing.
- Responsive layouts.
- Readable typography.
- Well-designed cards and content layouts.
- Subtle animations.
- Consistent design patterns across pages.

Avoid overly cluttered interfaces.

### 5.2 Navigation

Implement a consistent navigation system that allows users to access the application's primary features.

Navigation should include access to:

- Home / Community Feed
- Bike Builder
- My Creations
- Groups
- Profile

Use an appropriate navigation layout for desktop and mobile.

### 5.3 Dark and Light Mode

Implement a dark mode and light mode toggle.

- Provide a way to switch between themes.
- Ensure all major interface elements are styled appropriately in both themes.
- Apply the theme consistently across all pages and components.

### 5.4 Responsive Design

The application must adapt to different screen sizes.

- Desktop layouts should utilize available screen space effectively.
- Tablet layouts should adjust navigation and content appropriately.
- Mobile layouts should prioritize usability and accessible navigation.
- Cards, forms, catalogs, and the bike builder should adapt to smaller screens.

### 5.5 Animations

Use subtle animations to improve the user experience.

Examples include:

- Hover effects.
- Page transitions where appropriate.
- Modal transitions.
- Loading or interaction animations.
- Smooth UI transitions when changing bike components.
- Subtle feedback when saving, joining, leaving, or creating content.

Animations should not interfere with usability.

### 5.6 Pop-Up Ads

Implement simulated pop-up advertisements as a frontend feature.

- Use mock advertisements.
- Ads should be visually distinct from application content.
- Allow users to dismiss advertisements.
- Avoid advertisements that disrupt essential interactions.
- Ads must not require external advertising services.

## 6. Frontend State and Mock Data

Since no backend is being implemented, use mock data and frontend state to simulate application functionality.

The application should simulate:

- User accounts.
- Login and logout.
- User profile editing.
- Bike part catalog.
- Bike creation and editing.
- Bike component selection.
- Saving bike creations.
- Posts.
- Post creation, editing, and deletion.
- Groups.
- Group membership.
- Group creation.
- Search and filtering.
- Theme switching.
- Privacy settings.

Use an appropriate frontend state management approach.

Persisting simulated data locally using browser storage is acceptable if useful, but do not implement a database or backend.

Clearly separate mock data from UI components to make future backend integration easier.

## 7. Suggested Page Structure

Implement the following pages or equivalent views:

1. Login
2. Account Creation
3. Home / Community Feed
4. Post Details
5. Create / Edit Post
6. Bike Builder
7. Bike Parts Catalog
8. My Creations
9. Creation Details
10. Edit Creation
11. Group Discovery
12. Group Details
13. Create Group
14. User Profile
15. Edit Profile

These pages do not necessarily need to be separate routes if another frontend architecture is more appropriate, but they should be clearly accessible and functionally implemented.

## 8. Implementation Expectations

- Build a functional frontend, not just static mockups.
- Use reusable components.
- Use realistic mock data.
- Ensure interactions update the UI appropriately.
- Include appropriate empty states when users have no creations, posts, or groups.
- Include loading, confirmation, and feedback states where appropriate, simulated locally.
- Include appropriate validation for forms.
- Ensure buttons and interactive elements perform their intended frontend actions.
- Ensure navigation works.
- Avoid dead links and nonfunctional controls.
- Avoid unnecessarily complicated architecture.
- Keep the code organized and maintainable.

## 9. Scope Limitations

The following are explicitly out of scope:

- Backend implementation.
- Database creation or modification.
- Database connections.
- API development.
- Real authentication or authorization.
- Server-side validation.
- Real file storage.
- Real advertising integrations.
- Real-time chat or messaging.
- External services requiring API keys.

All functionality should be simulated locally through the frontend.

## 10. Final Goal

Deliver a cohesive, responsive, interactive Bikes R Us application that allows users to simulate creating accounts, building bikes from a parts catalog, saving creations, sharing posts, creating groups, and participating in a cycling community.

The frontend should be polished enough to demonstrate the application's functionality and design while remaining architecturally organized for future backend integration.
