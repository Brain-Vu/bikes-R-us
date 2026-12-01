export const seedUsers = [
  { username: 'alexrider', interests: ['Gravel', 'Bikepacking'], experience: 'Advanced', discipline: 'Gravel', privacy: 'Public', avatar: 'AR' },
  { username: 'morganwheels', interests: ['Road', 'Climbing'], experience: 'Intermediate', discipline: 'Road', privacy: 'Public', avatar: 'MW' },
  { username: 'junipercycles', interests: ['Mountain', 'Trail'], experience: 'Expert', discipline: 'Mountain', privacy: 'Public', avatar: 'JC' },
  { username: 'rileypark', interests: ['Commuting', 'City rides'], experience: 'Beginner', discipline: 'Commuter', privacy: 'Public', avatar: 'RP' },
];
export const parts = [
  { id:'p1', brand:'Canyon', type:'Frame', material:'Carbon', size:'Medium', name:'Grizl CF SL 7', category:'Frame', color:'#d0dfd3' },
  { id:'p2', brand:'Shimano', type:'Drivetrain', material:'Aluminum', size:'11-speed', name:'GRX RX810 Groupset', category:'Drivetrain', color:'#d6dbe0' },
  { id:'p3', brand:'ENVE', type:'Steering', material:'Carbon', size:'42 cm', name:'G Series Handlebar', threads:'Threadless', category:'Steering', color:'#e4dbc7' },
  { id:'p4', brand:'WTB', type:'Tire', material:'Rubber', size:'700×40c', name:'Riddler TCS', width:'40 mm', tubeType:'Tubeless ready', category:'Tire', color:'#d7d5c9' },
  { id:'p5', brand:'DT Swiss', type:'Wheels', material:'Aluminum', size:'700c', name:'G 1800 Spline', category:'Wheels', color:'#d9e1e4' },
  { id:'p6', brand:'Brooks', type:'Saddle', material:'Leather', size:'Standard', name:'C17 Cambium', category:'Saddle', color:'#dcc9b6' },
  { id:'p7', brand:'Specialized', type:'Frame', material:'Aluminum', size:'Large', name:'Diverge Comp E5', category:'Frame', color:'#d6d2e6' },
  { id:'p8', brand:'Continental', type:'Tire', material:'Rubber', size:'700×35c', name:'Terra Speed', width:'35 mm', tubeType:'Inner tube', category:'Tire', color:'#e3ddcf' },
  { id:'p9', brand:'Ritchey', type:'Steering', material:'Aluminum', size:'44 cm', name:'Comp VentureMax', threads:'Threadless', category:'Steering', color:'#d9d6cf' },
  { id:'p10', brand:'SRAM', type:'Drivetrain', material:'Aluminum', size:'12-speed', name:'Rival XPLR AXS', category:'Drivetrain', color:'#d9dce0' },
];
export const seedCreations = [
  { id:'c1', creator:'alexrider', name:'Sunday Somewhere', partIds:['p1','p2','p3','p4','p5','p6'], updated:'2 days ago', cover:'https://images.unsplash.com/photo-1511994298241-608e28f14fde?auto=format&fit=crop&w=1100&q=85', description:'A gravel setup made for the long way home.' },
  { id:'c2', creator:'morganwheels', name:'Alpine Express', partIds:['p7','p10','p8','p5','p9'], updated:'1 week ago', cover:'https://images.unsplash.com/photo-1544191696-15693072a16c?auto=format&fit=crop&w=1100&q=85', description:'Light, quick, and ready for big days out.' },
  { id:'c3', creator:'junipercycles', name:'Pine Line', partIds:['p1','p2','p4','p6'], updated:'3 weeks ago', cover:'https://images.unsplash.com/photo-1485965120184-e220f721d03e?auto=format&fit=crop&w=1100&q=85', description:'A capable all-road companion.' },
];
export const seedGroups = [
  { id:'g1', creator:'junipercycles', name:'Gravel Collective', icon:'⛰️', color:'#d9e9d7', description:'Big skies, loose surfaces, good company.', members:['alexrider','junipercycles','morganwheels'], tags:['Gravel','Routes','Bikepacking'] },
  { id:'g2', creator:'morganwheels', name:'Dawn Patrol', icon:'🌅', color:'#f2dfc9', description:'Early starts and quiet roads. All paces welcome.', members:['morganwheels','rileypark'], tags:['Road','Rides','Coffee'] },
  { id:'g3', creator:'rileypark', name:'City Rollers', icon:'🚲', color:'#dce4ec', description:'Making the everyday ride a little more fun.', members:['rileypark','alexrider'], tags:['Commuting','Urban','Tips'] },
  { id:'g4', creator:'alexrider', name:'Trailside', icon:'🌲', color:'#d9e6de', description:'Singletrack stories, trail care, and weekend laps.', members:['alexrider','junipercycles'], tags:['Mountain','Trail','Outdoors'] },
];
export const seedPosts = [
  { id:'post1', title:'Found my kind of quiet on the Lost Coast', description:'Three days, one overpacked bike, and the kind of headwind that makes the tailwind feel like a gift. Here are a few moments from the ride.', mediaLink:'', poster:'https://images.unsplash.com/photo-1471506480208-91b3a4cc78be?auto=format&fit=crop&w=1100&q=85', author:'alexrider', groupId:'g1', tags:['Bikepacking','Gravel','Adventure'], likes:48, time:'2h ago' },
  { id:'post2', title:'A little reminder to take the scenic route', description:'Left the usual loop behind this morning and followed the river until the road ran out. No plan, no rush. Just a really good ride.', mediaLink:'', poster:'https://images.unsplash.com/photo-1517649763962-0c623066013b?auto=format&fit=crop&w=1100&q=85', author:'morganwheels', groupId:'g2', tags:['Road','Morning ride'], likes:31, time:'5h ago' },
  { id:'post3', title:'My first build is finally ready for the dirt', description:'Months of saving, a few late nights in the garage, and a lot of help from this community. Meet the Pine Line.', mediaLink:'', poster:'https://images.unsplash.com/photo-1485965120184-e220f721d03e?auto=format&fit=crop&w=1100&q=85', author:'junipercycles', groupId:'g1', tags:['Build reveal','Gravel'], likes:76, time:'1d ago' },
  { id:'post4', title:'Tiny things that made my commute better', description:'Swapped to wider tires, added a front rack, and started taking the park route. The ride to work is now the best part of my day.', mediaLink:'', poster:'https://images.unsplash.com/photo-1507035895480-2b3156c31fc8?auto=format&fit=crop&w=1100&q=85', author:'rileypark', groupId:'g3', tags:['Commuting','Tips'], likes:24, time:'2d ago' },
];
