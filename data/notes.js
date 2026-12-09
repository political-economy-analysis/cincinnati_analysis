// Editable notes for the dashboard. Add findings here as research continues;
// the dashboard reads this file on load (refresh the page after editing).
//   shortlist: tract codes (2010) shown with a star and listed first
//   tracts[code].name: display name override; .notes: free text (shown in the report)
//   sna[name].notes: free text for a Cincinnati neighborhood report
window.NOTES = {
  shortlist: ['39061008000', '39061022700', '39061010900', '39061008501'],
  tracts: {
    '39061008000': {
      name: 'Winton Hills',
      notes: 'Leading option. Inside city limits; lowest upward mobility of any metro candidate and the most children. ' +
        'CMHA owns 19 parcels worth ~$37M here: Winton Terrace (1940-41, 608 units, 4848 Winneste Ave, south) and Findlater Gardens (1958, 649 units, 590 Dutch Colony Dr, north). ' +
        'Already in redevelopment: 2021 CMHA-Gorman agreement ("The Hills") covers both; Winton Terrace Phases I-II (402 units) are 100%-subsidized historic rehab, no market-rate units. ' +
        'HOPE VI pitch: make the later phases, especially Findlater, mixed income. See winton_hills_brief/ and stakeholders.md. ' +
        'Neighbors include College Hill, itself a candidate: check how high-opportunity the comparison tracts really are.'
    },
    '39061022700': {
      name: 'Lincoln Heights (village)',
      notes: 'Largest opportunity gap in the metro and poverty rising (41% to 57%). Separate village outside city limits, ' +
        'so a city bond is a hard sell; useful as a comparison or as a county-level argument.'
    },
    '39061010900': {
      name: 'Westwood (east)',
      notes: 'Largest gap among tracts inside the city. Moderate poverty; likely a new mixed-income development rather than a redevelopment.'
    },
    '39061008501': {
      name: 'Mount Airy / North Fairmount edge',
      notes: 'Poverty fell from 70% to 38%: may already be changing. Only scattered CMHA parcels; the former English Woods site is in the adjacent English Woods/North Fairmount SNA, not this tract.'
    }
  },
  sna: {}
};
