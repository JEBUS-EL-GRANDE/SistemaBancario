export default {
    default: {
        paths: ['features/**/*.feature'],
        import: ['features/step_definitions/**/*.mjs'],
        format: ['progress-bar', 'html:public/qa/cucumber-report.html'],
    },
};
