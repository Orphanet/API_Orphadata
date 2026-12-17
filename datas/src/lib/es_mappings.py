MAPPING_BY_PRODUCTS = {
  'product1': {
    "mappings" : {
        "properties" : {
          "Date" : {
            "type" : "text",
            "fields" : {
              "keyword" : {
                "type" : "keyword",
                "ignore_above" : 256
              }
            }
          },
          "DisorderDisorderAssociation" : {
            "properties" : {
              "DisorderDisorderAssociationType" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              },
              "RootDisorder" : {
                "properties" : {
                  "ORPHAcode" : {
                    "type" : "long"
                  },
                  "Preferred term" : {
                    "type" : "text",
                    "fields" : {
                      "keyword" : {
                        "type" : "keyword",
                        "ignore_above" : 256
                      }
                    }
                  }
                }
              },
              "TargetDisorder" : {
                "properties" : {
                  "ORPHAcode" : {
                    "type" : "long"
                  },
                  "Preferred term" : {
                    "type" : "text",
                    "fields" : {
                      "keyword" : {
                        "type" : "keyword",
                        "ignore_above" : 256
                      }
                    }
                  }
                }
              }
            }
          },
          "DisorderFlag" : {
            "properties" : {
              "Label" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              },
              "Value" : {
                "type" : "long"
              }
            }
          },
          "DisorderGroup" : {
            "type" : "text",
            "fields" : {
              "keyword" : {
                "type" : "keyword",
                "ignore_above" : 256
              }
            }
          },
          "ExternalReference" : {
            "type": 'nested',
            "properties" : {
            
            
            
            
              "DisorderMappingICDRelation" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              },
              "DisorderMappingICDRefUrl" : {
            "type" : "keyword"
        },

        "DisorderMappingICDRefUri" : {
            "type" : "keyword"
        },
              
              
              
              "DisorderMappingRelation" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              },
              "DisorderMappingValidationStatus" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              },
            "DisorderMappingICDRefUrl": {
                "type": "keyword"
            },

            "DisorderMappingICDRefUri": {
                "type": "keyword"
            },
              "Reference" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              },
              "Source" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              }
            }
          },
          "ORPHAcode" : {
            "type" : "long"
          },
          "OrphanetURL" : {
            "type" : "text",
            "fields" : {
              "keyword" : {
                "type" : "keyword",
                "ignore_above" : 256
              }
            }
          },
          "Preferred term" : {
            "type" : "text",
            "fields" : {
              "keyword" : {
                "type" : "keyword",
                "ignore_above" : 256
              }
            }
          },
          "SummaryInformation" : {
            "properties" : {
              "Definition" : {
                "type" : "text",
                "fields" : {
                  "keyword" : {
                    "type" : "keyword",
                    "ignore_above" : 256
                  }
                }
              }
            }
          },
          "Synonym" : {
            "type" : "text",
            "fields" : {
              "keyword" : {
                "type" : "keyword",
                "ignore_above" : 256
              }
            }
          },
          "Typology" : {
            "type" : "text",
            "fields" : {
              "keyword" : {
                "type" : "keyword",
                "ignore_above" : 256
              }
            }
          }
        }
      }
    },
  'product3': {'mappings': {}},
  'product4': {'mappings': {}},
'product6': {
    'mappings': {
        'properties': {
            'DisorderGeneAssociation': {
                'properties': {
                    'Gene': {
                        'properties': {
                            'Symbol': {
                                'type': 'keyword'
                            }
                        }
                    }
                }
            }
        }
    }
},
  'product7': {'mappings': {}},
  'product9_ages': {'mappings': {}},
  'product9_prev':{'mappings': {}},
  'generic': {'mappings': {}},
  }





