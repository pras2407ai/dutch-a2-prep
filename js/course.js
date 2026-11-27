// Course structure, taken from the course blueprint.
// Every module is one 15-minute session. A module becomes playable once its
// content file exists in content/modules/ and its id is listed in AVAILABLE.

export const AVAILABLE = new Set([
  'listening-a1-01',
  'listening-a1-02',
  'listening-a1-03',
  'listening-a1-04',
  'listening-a1-05',
  'listening-a1-06',
  'listening-a1-07',
  'listening-a1-08',
  'listening-a1-09',
  'listening-a1-10',
  'reading-a1-01',
  'reading-a1-02',
  'reading-a1-03',
  'reading-a1-04',
  'reading-a1-05',
  'reading-a1-06',
  'reading-a1-07',
  'reading-a1-08',
]);

export const PASS_MARK = 4; // out of 5
export const QUIZ_SIZE = 5;

const SECTION_DEFS = [
  {
    id: 'reading', name: 'Reading', nl: 'Lezen', due: '2027-03-31',
    quiz: 'A short text, then a multiple-choice question',
    levels: {
      A1: [['Signs and notices', 4], ['Numbers, prices, times, dates', 4], ['Shopping and ads', 4], ['Timetables', 4], ['Short messages', 4]],
      A2: [['Letters from the gemeente and agencies', 5], ['Forms and instructions', 5], ['Work', 5], ['Health', 5], ['Housing and neighbourhood', 5]],
      B1: [['Longer texts', 10]],
    },
  },
  {
    id: 'listening', name: 'Listening', nl: 'Luisteren', due: '2027-03-31',
    quiz: 'A short audio scene, then a multiple-choice question',
    levels: {
      A1: [['Dutch sounds', 6, ['Short and long vowels', 'ie, oe, eu and ui', 'ij/ei and ou/au', 'g and ch', 'r and sch', 'Putting the sounds together']],
        ['Numbers and times you hear', 4], ['Greetings and introductions', 4], ['Shop and café', 3], ['Directions', 3]],
      A2: [['Phone calls and appointments', 5], ['At the doctor', 5], ['At work', 5], ['Announcements', 5], ['At the counter', 5]],
      B1: [['Longer conversations', 10]],
    },
  },
  {
    id: 'writing', name: 'Writing', nl: 'Schrijven', due: '2027-04-30',
    quiz: 'Form fields and short messages, checked against a model answer',
    levels: {
      A1: [['Spelling your details', 2], ['Personal forms', 3], ['Short notes', 3]],
      A2: [['Forms for appointments and services', 4], ['Short messages and emails', 6], ['Short texts about yourself', 4]],
      B1: [['Longer emails', 5]],
    },
  },
  {
    id: 'speaking', name: 'Speaking', nl: 'Spreken', due: '2027-06-30',
    quiz: 'A picture or video prompt, then a recorded answer',
    levels: {
      A1: [['Pronunciation drills', 3], ['Introducing yourself', 3], ['Numbers, times, spelling', 2]],
      A2: [['Talking about a picture', 4], ['Your daily life', 4], ['Asking and arranging', 3], ['Giving an opinion', 3]],
      B1: [['Longer answers', 5]],
    },
  },
  {
    id: 'knm', name: 'KNM', nl: 'Kennis van de Nederlandse Maatschappij', due: '2027-06-30',
    quiz: 'A short situation in A2 Dutch, then a multiple-choice question',
    levels: {
      A2: [['Work and income', 3], ['Housing', 3], ['Health and health care', 3], ['Government agencies', 3],
        ['Education and upbringing', 2], ['Manners, values and norms', 2], ['History and geography', 2], ['The state and the rule of law', 2]],
    },
  },
];

function build() {
  return SECTION_DEFS.map((s) => {
    const modules = [];
    const units = [];
    for (const level of ['A1', 'A2', 'B1']) {
      const defs = s.levels[level];
      if (!defs) continue;
      let n = 0;
      for (const [unitName, count, titles] of defs) {
        const unit = { name: unitName, level, modules: [] };
        for (let i = 0; i < count; i++) {
          n += 1;
          const id = `${s.id}-${level.toLowerCase()}-${String(n).padStart(2, '0')}`;
          const title = titles ? titles[i] : count > 1 ? `${unitName} ${i + 1}` : unitName;
          const m = { id, section: s.id, level, unit: unitName, title, optional: level === 'B1', index: modules.length };
          modules.push(m);
          unit.modules.push(m);
        }
        units.push(unit);
      }
    }
    return { ...s, modules, units, required: modules.filter((m) => !m.optional).length };
  });
}

export const SECTIONS = build();
export const MODULES = Object.fromEntries(SECTIONS.flatMap((s) => s.modules).map((m) => [m.id, m]));
export const sectionById = (id) => SECTIONS.find((s) => s.id === id);

// The calendar from the blueprint: which section to work on today.
export function todaysFocus(date = new Date()) {
  const d = date.toISOString().slice(0, 10);
  const start = Date.parse('2026-12-01');
  const dayNo = Math.max(0, Math.floor((Date.parse(d) - start) / 864e5));
  const alt = (a, b) => (dayNo % 2 === 0 ? a : b);
  if (d <= '2027-03-14') return { sections: [alt('reading', 'listening'), alt('listening', 'reading')], label: 'Reading and Listening block' };
  if (d <= '2027-03-31') return { sections: ['reading', 'listening'], label: 'Mock exams for Reading and Listening', mock: true };
  if (d <= '2027-04-25') return { sections: ['writing'], label: 'Writing block' };
  if (d <= '2027-04-30') return { sections: ['writing'], label: 'Mock exam for Writing', mock: true };
  if (d <= '2027-06-20') return { sections: [alt('speaking', 'knm'), alt('knm', 'speaking')], label: 'Speaking and KNM block' };
  return { sections: ['speaking', 'knm'], label: 'Mock exams for Speaking and KNM', mock: true };
}
