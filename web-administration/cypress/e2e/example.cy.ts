// https://docs.cypress.io/api/introduction/api.html

describe('My First Test', () => {
  it('visits the app root url', () => {
    cy.visit('/')
    cy.origin('https://auth.debug.mm.spatialhub.cz', () => {
        cy.get('input[name=username]').type('manager@harvestor.com')
        cy.get('input[name=password]').type('heslo')
        cy.get('input[type=submit]').click()
    })
  })
})
